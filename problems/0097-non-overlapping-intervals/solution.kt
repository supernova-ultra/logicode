class Solution {
    fun eraseOverlapIntervals(intervals: Array<IntArray>): Int {
        intervals.sortBy { it[1] }
        var kept = 0
        var end = Long.MIN_VALUE
        for (it in intervals) {
            if (it[0] >= end) {
                kept++
                end = it[1].toLong()
            }
        }
        return intervals.size - kept
    }
}
