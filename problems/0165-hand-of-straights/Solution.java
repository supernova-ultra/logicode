class Solution {
    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;
        TreeMap<Integer, Integer> count = new TreeMap<>();
        for (int x : hand) count.merge(x, 1, Integer::sum);
        for (int x : count.keySet()) {
            int c = count.get(x);
            if (c == 0) continue;
            for (long y = x; y < (long) x + groupSize; y++) {
                Integer have = y > Integer.MAX_VALUE ? null : count.get((int) y);
                if (have == null || have < c) return false;
                count.put((int) y, have - c);
            }
        }
        return true;
    }
}
