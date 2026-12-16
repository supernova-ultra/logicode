class Solution {
public:
    int minCost(int n, vector<int>& cuts) {
        vector<int> c = cuts;
        sort(c.begin(), c.end());
        c.insert(c.begin(), 0);
        c.push_back(n);
        int m = c.size();
        vector<vector<long long>> dp(m, vector<long long>(m, 0));
        for (int len = 2; len < m; len++) {
            for (int i = 0; i + len < m; i++) {
                int j = i + len;
                long long best = LLONG_MAX;
                for (int k = i + 1; k < j; k++) best = min(best, dp[i][k] + dp[k][j]);
                dp[i][j] = best + c[j] - c[i];
            }
        }
        return dp[0][m - 1];
    }
};
