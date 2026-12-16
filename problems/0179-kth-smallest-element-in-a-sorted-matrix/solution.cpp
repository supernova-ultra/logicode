class Solution {
public:
    int kthSmallest(vector<vector<int>>& matrix, int k) {
        int n = matrix.size();
        auto count = [&](long long x) {
            long long total = 0;
            int r = n - 1, c = 0;
            while (r >= 0 && c < n) {
                if (matrix[r][c] <= x) { total += r + 1; c++; }
                else r--;
            }
            return total;
        };
        long long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            if (count(mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return (int)lo;
    }
};
