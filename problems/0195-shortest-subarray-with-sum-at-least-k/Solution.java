class Solution {
    public int shortestSubarray(int[] nums, int k) {
        int n = nums.length;
        long[] P = new long[n + 1];
        for (int i = 0; i < n; i++) P[i + 1] = P[i] + nums[i];
        int[] dq = new int[n + 1];
        int head = 0, tail = 0, best = n + 1;
        for (int j = 0; j <= n; j++) {
            while (head < tail && P[j] - P[dq[head]] >= k) best = Math.min(best, j - dq[head++]);
            while (head < tail && P[dq[tail - 1]] >= P[j]) tail--;
            dq[tail++] = j;
        }
        return best <= n ? best : -1;
    }
}
