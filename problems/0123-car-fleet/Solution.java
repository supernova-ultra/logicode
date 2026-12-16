class Solution {
    public int carFleet(int target, int[] position, int[] speed) {
        int n = position.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(position[b], position[a]));
        int fleets = 0;
        long leadD = 0, leadS = 1;
        for (int i : order) {
            long d = target - position[i], s = speed[i];
            if (fleets == 0 || d * leadS > leadD * s) {
                fleets++;
                leadD = d;
                leadS = s;
            }
        }
        return fleets;
    }
}
