class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[1], b[1]));
        int kept = 0;
        long end = Long.MIN_VALUE;
        for (int[] it : intervals) {
            if (it[0] >= end) {
                kept++;
                end = it[1];
            }
        }
        return intervals.length - kept;
    }
}
