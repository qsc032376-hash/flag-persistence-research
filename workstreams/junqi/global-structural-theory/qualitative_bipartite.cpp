// Exact upper bounds for chronological internal insertions in a biregular bipartite prefix.
// Build with c++ -O3 -std=c++17 qualitative_bipartite.cpp -o /tmp/qual-bip.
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

std::vector<Cell> activity_cells(Integer holes_lo, Integer holes_hi, int activity_mesh, int blocks) {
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
                strong_hi * strong_hi + weak_hi * (holes_hi + std::min(holes_hi, strong_hi)));
            Integer live_hi = (scale - holes_lo) * (scale - active_lo) + holes_hi * weak_hi;
            cells.push_back({scale - active_lo, scale - active_hi, weak_hi, live_hi,
                             static_cast<int>(capacity * blocks / square)});
        }
    }
    return cells;
}

std::vector<Integer> live_table(Integer holes_lo, Integer holes_hi, int activity_mesh, int blocks) {
    const int width = blocks + 1;
    const auto cells = activity_cells(holes_lo, holes_hi, activity_mesh, blocks);
    std::vector<Integer> table(width * width);
    // Fill unordered pairs of boxes, then reflect to obtain ordered pairs.
    for (std::size_t i = 0; i < cells.size(); ++i) {
        const auto& a = cells[i];
        Integer* row = table.data() + a.capacity * width;
        for (std::size_t j = 0; j <= i; ++j) {
            const auto& b = cells[j];
            Integer holes_lower = holes_lo * std::max<Integer>(
                0, a.inactive_lo + b.inactive_lo - scale);
            Integer upper = std::min({(scale - holes_lo) * scale, a.live_hi, b.live_hi,
                a.inactive_hi * b.inactive_hi - holes_lower + holes_hi * (a.weak_hi + b.weak_hi)});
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
    // a and b need not sum to the scale, permitting outward-rounded products.
    Integer product = 1;
    for (int i = 0; i < exponent; ++i) product *= a;
    for (int i = exponent; i < 4; ++i) product *= b;
    constexpr Integer divisor = proportion_scale * proportion_scale
                                * proportion_scale * proportion_scale / weight_scale;
    return (product + divisor - 1) / divisor;
}

void certify(int activity_mesh, int blocks, int holes_start, int holes_stop,
             int holes_step, int unequal_start, bool equal_case) {
    Integer worst_equal = -1, worst_biregular = -1;
    int equal_lo = -1, worst_proportion = -1, worst_holes = -1;
    for (int lo = holes_start; lo < holes_stop; lo += holes_step) {
        int hi = std::min(holes_stop, lo + holes_step);
        auto table = live_table(lo, hi, activity_mesh, blocks);
        if (equal_case) {
            Integer upper = blocks * (square - Integer(lo) * lo) + path_upper(table, 1, 1, blocks);
            if (upper > worst_equal) {
                worst_equal = upper;
                equal_lo = lo;
            }
        }
        if (lo < unequal_start) continue;
        for (int a_lo = 0; a_lo < 500; ++a_lo) {
            int a_hi = a_lo + 1;
            // a^3 b is increasing on [0,.5], ab^3 peaks at .25.
            int peak = std::clamp(250, a_lo, a_hi);
            Integer left = weight_ceiling(a_hi, 1000 - a_hi, 3);
            Integer right = weight_ceiling(peak, 1000 - peak, 1);
            Integer cross = weight_ceiling(a_hi, 1000 - a_hi, 2);
            Integer candidate = cross * blocks * (square - Integer(lo) * lo)
                              + path_upper(table, left, right, blocks);
            if (candidate > worst_biregular) {
                worst_biregular = candidate;
                worst_proportion = a_lo;
                worst_holes = lo;
            }
        }
    }
    if (equal_case) {
        Integer denominator = 32 * blocks * square;
        std::cout << "equal side, holes [" << holes_start << ',' << holes_stop << "]/12000, upper "
                  << worst_equal << '/' << denominator << "\nworst hole interval ["
                  << equal_lo << ',' << std::min(holes_stop, equal_lo + holes_step) << "]/12000\n";
        assert(worst_equal * 100000 < 4370 * denominator);
    }
    Integer denominator = 2 * blocks * square * weight_scale;
    std::cout << "all smaller sides [0,.5], holes [" << unequal_start << ',' << holes_stop
              << "]/12000, mesh " << activity_mesh << ", blocks " << blocks
              << ", upper " << worst_biregular << '/' << denominator << "\n"
              << "worst smaller side [" << worst_proportion << ',' << worst_proportion+1
              << "]/1000, holes [" << worst_holes << ',' << std::min(holes_stop, worst_holes+holes_step)
              << "]/12000\n";
    assert(worst_biregular < 43727 * (denominator / 1000000));
}

int main() {
    certify(120, 260, 0, 2688, 30, 480, true);
    certify(240, 600, 240, 480, 12, 240, false);
}
