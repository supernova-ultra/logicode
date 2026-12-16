class Solution {
    public String getPermutation(int n, long k) {
        List<Integer> nums = new ArrayList<>();
        for (int i = 1; i <= n; i++) nums.add(i);
        long[] fact = new long[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i;
        k--;
        StringBuilder sb = new StringBuilder();
        for (int i = n; i >= 1; i--) {
            int idx = (int) (k / fact[i - 1]);
            k %= fact[i - 1];
            if (sb.length() > 0) sb.append(' ');
            sb.append(nums.remove(idx));
        }
        return sb.toString();
    }
}
