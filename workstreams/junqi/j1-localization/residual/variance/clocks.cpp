// Adapted from Junqi, global-structural-theory/qualitative_bipartite.cpp.
// Certified tables with distinct mean-hole and individual-hole parameters.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Integer = std::int64_t;
constexpr Integer scale = 12000;
constexpr Integer square = scale * scale;
constexpr Integer cap_increment = 104;

struct Cell {
    Integer inactive_hi, inactive_lo, weak_hi, live_hi;
    int capacity;
};

std::vector<Cell> activity_cells(Integer holes_lo, Integer cap, int activity_mesh, int blocks) {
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
                strong_hi * strong_hi + weak_hi * (cap + std::min(cap, strong_hi)));
            Integer live_hi = (scale - holes_lo) * (scale - active_lo) + cap * weak_hi;
            cells.push_back({scale - active_lo, scale - active_hi, weak_hi, live_hi,
                             static_cast<int>(capacity * blocks / square)});
        }
    }
    return cells;
}

std::vector<Integer> live_table(Integer holes_lo, Integer holes_hi, int activity_mesh, int blocks) {
    const int width = blocks + 1;
    const Integer cap = holes_hi + cap_increment;
    const auto cells = activity_cells(holes_lo, cap, activity_mesh, blocks);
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
                a.inactive_hi * b.inactive_hi - holes_lower + cap * (a.weak_hi + b.weak_hi)});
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

Integer path_upper(const std::vector<Integer>& table, int blocks) {
    const int width = blocks + 1;
    std::vector<Integer> reward(width * width);
    for (int i = 0; i <= blocks; ++i) {
        for (int j = 0; j <= blocks; ++j) {
            if (i + j == 0) continue;
            Integer best = 0;
            Integer live = table[std::max(i - 1, 0) * width + std::max(j - 1, 0)];
            if (i > 0) best = reward[(i - 1) * width + j] + live;
            if (j > 0) best = std::max(best, reward[i * width + j - 1] + live);
            reward[i * width + j] = best;
        }
    }
    return reward.back();
}

void certify(int mesh, int blocks, int start, int stop, int step) {
    Integer worst = -1;
    int at = -1;
    for (int lo = start; lo < stop; lo += step) {
        int hi = std::min(stop, lo+step);
        auto table = live_table(lo, hi, mesh, blocks);
        Integer score = blocks*(square-Integer(lo)*lo)+path_upper(table, blocks);
        if (score > worst) {
            worst = score;
            at = lo;
        }
    }
    Integer denominator = 32*blocks*square;
    std::cout << start << " " << stop << " " << step << " " << mesh << " "
              << blocks << " " << at << " " << worst << " " << denominator << "\n";
    assert(worst > 0 && worst*100000 < 4360*denominator);
}

int main() {
    certify(120, 380, 0, 2400, 30);
    certify(160, 600, 2400, 2580, 18);
    certify(240, 960, 2580, 2664, 12);
}
