class Solution {
    public int[] countSmaller(int[] nums) {
        final int OFFSET = 10001, M = 20001;
        int[] tree = new int[M + 1];
        int n = nums.length;
        int[] res = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int s = 0;
            for (int j = nums[i] + OFFSET - 1; j > 0; j -= j & -j) s += tree[j];
            res[i] = s;
            for (int j = nums[i] + OFFSET; j <= M; j += j & -j) tree[j]++;
        }
        return res;
    }
}
