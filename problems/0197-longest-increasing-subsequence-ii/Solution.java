class Solution {
    private int[] tree;
    private int size;

    public int lengthOfLIS(int[] nums, int k) {
        int maxV = 0;
        for (int x : nums) maxV = Math.max(maxV, x);
        size = 1;
        while (size <= maxV) size *= 2;
        tree = new int[2 * size];
        int best = 0;
        for (int x : nums) {
            int cur = query(Math.max(0, x - k), x - 1) + 1;
            best = Math.max(best, cur);
            for (int i = x + size; i > 0 && tree[i] < cur; i >>= 1) tree[i] = cur;
        }
        return best;
    }

    private int query(int l, int r) {
        int m = 0;
        for (l += size, r += size + 1; l < r; l >>= 1, r >>= 1) {
            if ((l & 1) == 1) m = Math.max(m, tree[l++]);
            if ((r & 1) == 1) m = Math.max(m, tree[--r]);
        }
        return m;
    }
}
