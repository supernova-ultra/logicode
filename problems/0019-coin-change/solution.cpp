class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        int inf = amount + 1;
        vector<int> dp(amount + 1, inf);
        dp[0] = 0;
        for (int x = 1; x <= amount; x++) {
            for (int c : coins) {
                if (c <= x) dp[x] = min(dp[x], dp[x - c] + 1);
            }
        }
        return dp[amount] == inf ? -1 : dp[amount];
    }
};
