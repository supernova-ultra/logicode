class Solution {
    public int change(int amount, int[] coins) {
        int[] ways = new int[amount + 1];
        ways[0] = 1;
        for (int c : coins) {
            for (int s = c; s <= amount; s++) ways[s] += ways[s - c];
        }
        return ways[amount];
    }
}
