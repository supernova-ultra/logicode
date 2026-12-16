class Solution {
    public boolean predictTheWinner(int[] nums) {
        int n = nums.length;
        long[] dp = new long[n];
        for (int i = 0; i < n; i++) dp[i] = nums[i];
        for (int l = n - 2; l >= 0; l--) {
            for (int r = l + 1; r < n; r++) {
                dp[r] = Math.max(nums[l] - dp[r], nums[r] - dp[r - 1]);
            }
        }
        return dp[n - 1] >= 0;
    }
}
