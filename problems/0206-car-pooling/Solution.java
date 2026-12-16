class Solution {
    public boolean carPooling(int[][] trips, int capacity) {
        int n = trips.length;
        long[] events = new long[2 * n];
        // Pack (point, change) into one long: point * 512 + (change + 256) keeps -p before +p.
        for (int i = 0; i < n; i++) {
            int p = trips[i][0];
            events[2 * i] = (long) trips[i][1] * 512 + (p + 256);
            events[2 * i + 1] = (long) trips[i][2] * 512 + (-p + 256);
        }
        Arrays.sort(events);
        long load = 0;
        for (long e : events) {
            load += (e % 512) - 256;
            if (load > capacity) return false;
        }
        return true;
    }
}
