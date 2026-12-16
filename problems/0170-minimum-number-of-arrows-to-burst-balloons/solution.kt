class Solution {
    fun findMinArrowShots(points: Array<IntArray>): Int {
        // Sort by start and keep the smallest end of the current group.
        points.sortWith(compareBy { it[0] })
        var count = 1
        var end = points[0][1]
        for (i in 1 until points.size) {
            if (points[i][0] > end) {
                count++
                end = points[i][1]
            } else {
                end = minOf(end, points[i][1])
            }
        }
        return count
    }
}
