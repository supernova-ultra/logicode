class Solution {
    public int findMaximumXOR(int[] nums) {
        int n = nums.length;
        int[][] child = new int[2][n * 31 + 1];
        int size = 1;
        for (int x : nums) {
            int node = 0;
            for (int b = 30; b >= 0; b--) {
                int t = (x >> b) & 1;
                if (child[t][node] == 0) child[t][node] = size++;
                node = child[t][node];
            }
        }
        int best = 0;
        for (int x : nums) {
            int node = 0, cur = 0;
            for (int b = 30; b >= 0; b--) {
                int t = (x >> b) & 1;
                if (child[1 - t][node] != 0) {
                    cur |= 1 << b;
                    node = child[1 - t][node];
                } else {
                    node = child[t][node];
                }
            }
            best = Math.max(best, cur);
        }
        return best;
    }
}
