class Solution {
    fun carPooling(trips: Array<IntArray>, capacity: Int): Boolean {
        // Coordinate compression + a difference array over the distinct points.
        val pts = IntArray(trips.size * 2)
        for ((i, t) in trips.withIndex()) { pts[2 * i] = t[1]; pts[2 * i + 1] = t[2] }
        pts.sort()
        var m = 0
        for (x in pts) if (m == 0 || pts[m - 1] != x) pts[m++] = x
        val diff = LongArray(m + 1)
        for (t in trips) {
            diff[java.util.Arrays.binarySearch(pts, 0, m, t[1])] += t[0].toLong()
            diff[java.util.Arrays.binarySearch(pts, 0, m, t[2])] -= t[0].toLong()
        }
        var load = 0L
        for (i in 0 until m) {
            load += diff[i]          // drop-offs and pick-ups at one point are netted together
            if (load > capacity) return false
        }
        return true
    }
}
