class Solution {
    public int sumSubarrayMins(int[] arr) {
        final long MOD = 1_000_000_007L;
        int n = arr.length;
        int[] left = new int[n], right = new int[n], stack = new int[n];
        Arrays.fill(right, n);
        int top = 0;
        for (int i = 0; i < n; i++) {
            while (top > 0 && arr[stack[top - 1]] >= arr[i]) right[stack[--top]] = i;
            left[i] = top > 0 ? stack[top - 1] : -1;
            stack[top++] = i;
        }
        long total = 0;
        for (int i = 0; i < n; i++) {
            total = (total + (long) arr[i] * (i - left[i]) % MOD * (right[i] - i)) % MOD;
        }
        return (int) total;
    }
}
