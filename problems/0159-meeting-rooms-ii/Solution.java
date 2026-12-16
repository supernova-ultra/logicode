class Solution {
    public int minMeetingRooms(int[][] intervals) {
        int n = intervals.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = intervals[i][0];
            ends[i] = intervals[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int busy = 0, best = 0, j = 0;
        for (int s : starts) {
            while (ends[j] <= s) {
                busy--;
                j++;
            }
            busy++;
            best = Math.max(best, busy);
        }
        return best;
    }
}
