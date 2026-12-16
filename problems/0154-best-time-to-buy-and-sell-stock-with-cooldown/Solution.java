class Solution {
    public int maxProfit(int[] prices) {
        int NEG = Integer.MIN_VALUE / 2;
        int hold = NEG, sold = NEG, rest = 0;
        for (int p : prices) {
            int h = Math.max(hold, rest - p), s = hold + p, r = Math.max(rest, sold);
            hold = h;
            sold = s;
            rest = r;
        }
        return Math.max(sold, rest);
    }
}
