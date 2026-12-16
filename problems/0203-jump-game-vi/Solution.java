class Solution {
    public int maxResult(int[] nums, int k) {
        int n = nums.length;
        int[] best = new int[n];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        best[0] = nums[0];
        dq[tail++] = 0;
        for (int i = 1; i < n; i++) {
            if (dq[head] < i - k) head++;
            best[i] = nums[i] + best[dq[head]];
            while (tail > head && best[dq[tail - 1]] <= best[i]) tail--;
            dq[tail++] = i;
        }
        return best[n - 1];
    }
}
