class Solution {
    public int minCost(int n, int[] cuts) {
        int m = cuts.length + 2;
        int[] c = new int[m];
        int[] sorted = cuts.clone();
        Arrays.sort(sorted);
        for (int i = 0; i < cuts.length; i++) c[i + 1] = sorted[i];
        c[m - 1] = n;
        long[][] dp = new long[m][m];
        for (int len = 2; len < m; len++) {
            for (int i = 0; i + len < m; i++) {
                int j = i + len;
                long best = Long.MAX_VALUE;
                for (int k = i + 1; k < j; k++) best = Math.min(best, dp[i][k] + dp[k][j]);
                dp[i][j] = best + c[j] - c[i];
            }
        }
        return (int) dp[0][m - 1];
    }
}
