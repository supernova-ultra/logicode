class Solution {
public:
    int maxCoins(vector<int>& nums) {
        int n = nums.size() + 2;
        vector<int> a(n, 1);
        for (size_t i = 0; i < nums.size(); i++) a[i + 1] = nums[i];
        vector<vector<int>> dp(n, vector<int>(n, 0));
        for (int len = 2; len < n; len++) {
            for (int l = 0; l + len < n; l++) {
                int r = l + len, best = 0;
                for (int k = l + 1; k < r; k++) best = max(best, dp[l][k] + a[l] * a[k] * a[r] + dp[k][r]);
                dp[l][r] = best;
            }
        }
        return dp[0][n - 1];
    }
};
