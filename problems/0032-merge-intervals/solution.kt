class Solution {
    fun merge(intervals: Array<IntArray>): Array<IntArray> {
        intervals.sortBy { it[0] }
        val out = mutableListOf(intervals[0].copyOf())
        for (i in 1 until intervals.size) {
            val last = out.last()
            if (intervals[i][0] <= last[1]) {
                last[1] = maxOf(last[1], intervals[i][1])
            } else {
                out.add(intervals[i].copyOf())
            }
        }
        return out.toTypedArray()
    }
}
