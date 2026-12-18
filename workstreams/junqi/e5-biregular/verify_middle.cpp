// Integer verification for the middle range of maximum missing fractions.
// Adapted from ../global-structural-theory/qualitative_bipartite.cpp.
// The state table now distinguishes the maximum from the mean. The aspect
// grid is evaluated at points and the accompanying proof interpolates.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Integer = std::int64_t;
constexpr Integer scale = 12000;
constexpr Integer square = scale * scale;

struct Cell {
    Integer inactive_hi, inactive_lo, weak_hi, live_hi;
    int capacity;
};

std::vector<Cell> activity_cells(Integer mean_lo, Integer cap_hi, int activity_mesh, int blocks) {
    assert(scale % activity_mesh == 0);
    std::vector<Cell> cells;
    for (int a = 0; a <= activity_mesh; ++a) {
        Integer active_lo = a * (scale / activity_mesh);
        Integer active_hi = std::min(scale, active_lo + scale / activity_mesh);
        for (int w = 0; w <= a; ++w) {
            Integer strong_lo = w * (scale / activity_mesh);
            Integer strong_hi = std::min(scale, strong_lo + scale / activity_mesh);
            Integer weak_hi = active_hi - strong_lo;
            Integer capacity = std::min(active_hi * active_hi,
                strong_hi * strong_hi + weak_hi * (cap_hi + std::min(cap_hi, strong_hi)));
            Integer live_hi = std::min(scale * (scale - active_lo),
                (scale - mean_lo) * scale - (scale - cap_hi) * active_lo) + cap_hi * weak_hi;
            cells.push_back({scale - active_lo, scale - active_hi, weak_hi, live_hi,
                             static_cast<int>(capacity * blocks / square)});
        }
    }
    return cells;
}

std::vector<Integer> live_table(Integer mean_lo, Integer cap_hi, int activity_mesh, int blocks) {
    const int width = blocks + 1;
    const auto cells = activity_cells(mean_lo, cap_hi, activity_mesh, blocks);
    std::vector<Integer> table(width * width);
    // Fill unordered pairs of boxes, then reflect to obtain ordered pairs.
    for (std::size_t i = 0; i < cells.size(); ++i) {
        const auto& a = cells[i];
        Integer* row = table.data() + a.capacity * width;
        for (std::size_t j = 0; j <= i; ++j) {
            const auto& b = cells[j];
            Integer holes_lower = std::max<Integer>(0, (mean_lo - 2 * cap_hi) * scale
                                                     + cap_hi * (a.inactive_lo + b.inactive_lo));
            Integer upper = std::min({(scale - mean_lo) * scale, a.live_hi, b.live_hi,
                a.inactive_hi * b.inactive_hi - holes_lower + cap_hi * (a.weak_hi + b.weak_hi)});
            row[b.capacity] = std::max(row[b.capacity], upper);
        }
    }
    for (int i = 0; i <= blocks; ++i) {
        for (int j = 0; j < i; ++j) {
            Integer both = std::max(table[i * width + j], table[j * width + i]);
            table[i * width + j] = table[j * width + i] = both;
        }
    }
    // A cell with larger edge capacity can accommodate any smaller requirement.
    for (int i = blocks; i >= 0; --i) {
        for (int j = blocks; j >= 0; --j) {
            auto& upper = table[i * width + j];
            if (i < blocks) upper = std::max(upper, table[(i + 1) * width + j]);
            if (j < blocks) upper = std::max(upper, table[i * width + j + 1]);
        }
    }
    return table;
}

Integer path_upper(const std::vector<Integer>& table, Integer weight_a, Integer weight_b, int blocks) {
    const int width = blocks + 1;
    std::vector<Integer> reward(width * width);
    for (int i = 0; i <= blocks; ++i) {
        for (int j = 0; j <= blocks; ++j) {
            if (i + j == 0) continue;
            Integer best = 0;
            Integer live = table[std::max(i - 1, 0) * width + std::max(j - 1, 0)];
            if (i > 0) best = reward[(i - 1) * width + j] + weight_a * live;
            if (j > 0) best = std::max(best, reward[i * width + j - 1] + weight_b * live);
            reward[i * width + j] = best;
        }
    }
    return reward.back();
}

constexpr Integer proportion_scale = 1000;
constexpr Integer weight_scale = 1000000;
Integer weight_ceiling(Integer a, Integer b, int exponent) {
    Integer product = 1;
    for (int i = 0; i < exponent; ++i) product *= a;
    for (int i = exponent; i < 4; ++i) product *= b;
    constexpr Integer divisor = proportion_scale * proportion_scale
                                * proportion_scale * proportion_scale / weight_scale;
    return (product + divisor - 1) / divisor;
}

void verify(int begin, int end, int step, int mesh, int blocks) {
    Integer worst = -1;
    int worst_aspect = -1, worst_cap = -1;
    for (int lo = begin; lo < end; lo += step) {
        const int hi = std::min(end, lo + step);
        const Integer mean_lo = 49 * lo / 50;
        const auto table = live_table(mean_lo, hi, mesh, blocks);
        for (int a = 250; a <= 500; a += 5) {
            const Integer first = weight_ceiling(a, 1000 - a, 3);
            const Integer second = weight_ceiling(a, 1000 - a, 1);
            const Integer cross = weight_ceiling(a, 1000 - a, 2);
            const Integer candidate = cross * blocks * (square - mean_lo * mean_lo)
                                    + path_upper(table, first, second, blocks);
            if (candidate > worst) {
                worst = candidate;
                worst_aspect = a;
                worst_cap = lo;
            }
        }
    }
    const Integer denominator = 2 * blocks * square * weight_scale;
    const Integer limit = 43710 * (denominator / 1000000);
    std::cout << "cap [" << begin << ',' << end << "]/12000, step " << step
              << ", mesh " << mesh << ", T " << blocks << ", max " << worst << '/'
              << denominator << " at " << worst_cap << "/12000, a " << worst_aspect
              << "/1000 " << (worst < limit ? "PASS" : "FAIL") << std::endl;
    assert(worst < limit);
}

int main() {
    verify(240, 360, 24, 240, 650);
    verify(360, 540, 36, 160, 450);
    verify(540, 2340, 60, 120, 300);
    verify(2340, 2640, 30, 160, 450);
    verify(2640, 2760, 12, 240, 650);
}
