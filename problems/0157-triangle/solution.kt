class Solution {
    fun minimumTotal(triangle: Array<IntArray>): Int {
        // Top-down: the row ends have a single parent.
        var prev = intArrayOf(triangle[0][0])
        for (i in 1 until triangle.size) {
            val row = triangle[i]
            val cur = IntArray(i + 1)
            for (j in 0..i) {
                val fromLeft = if (j > 0) prev[j - 1] else Int.MAX_VALUE
                val fromAbove = if (j < i) prev[j] else Int.MAX_VALUE
                cur[j] = row[j] + minOf(fromLeft, fromAbove)
            }
            prev = cur
        }
        return prev.min()
    }
}
