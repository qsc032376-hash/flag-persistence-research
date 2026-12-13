// Integer driver for the aspect certificate. Reuse precisely the verified path grid.
#define main focused_cases_main
#include "focused_cap.cpp"
#undef main

int main() {
    I aspect, cap, lower, upper;
    while (cin >> aspect >> cap >> lower >> upper) {
        assert(0 < aspect && aspect <= S/2);
        assert(lower <= upper && upper <= S && upper > 0);
        I row = up(S * aspect, S - aspect);
        I col = up(S * (S - aspect), aspect);
        if (!run({"aspect", cap, lower, upper, row, col, 300000})) return 1;
    }
    return cin.eof() ? 0 : 1;
}
