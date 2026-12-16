class Solution {
    fun insert(intervals: Array<IntArray>, newInterval: IntArray): Array<IntArray> {
        val out = ArrayList<IntArray>()
        var s = newInterval[0]
        var e = newInterval[1]
        var i = 0
        val n = intervals.size
        while (i < n && intervals[i][1] < s) out.add(intervals[i++])
        while (i < n && intervals[i][0] <= e) {
            s = minOf(s, intervals[i][0])
            e = maxOf(e, intervals[i][1])
            i++
        }
        out.add(intArrayOf(s, e))
        while (i < n) out.add(intervals[i++])
        return out.toTypedArray()
    }
}
