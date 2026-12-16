class Solution {
public:
    int minDays(vector<int>& bloomDay, int m, int k) {
        if ((long long)m * k > (long long)bloomDay.size()) return -1;
        auto ok = [&](int d) {
            int bouquets = 0, run = 0;
            for (int b : bloomDay) {
                if (b <= d) {
                    if (++run == k) { bouquets++; run = 0; }
                } else run = 0;
            }
            return bouquets >= m;
        };
        int lo = *min_element(bloomDay.begin(), bloomDay.end());
        int hi = *max_element(bloomDay.begin(), bloomDay.end());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (ok(mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
