class Solution {
    fun maxPoints(points: Array<IntArray>): Int {
        // For every pair (i, j) count the points k on the line through them with a cross product.
        // O(n³) = 2.7·10^7 for n = 300: fine for a check, and it uses no division at all.
        val n = points.size
        if (n <= 2) return n
        var best = 2
        for (i in 0 until n) {
            for (j in i + 1 until n) {
                val dx = (points[j][0] - points[i][0]).toLong()
                val dy = (points[j][1] - points[i][1]).toLong()
                var c = 2
                for (k in j + 1 until n) {
                    val ex = (points[k][0] - points[i][0]).toLong()
                    val ey = (points[k][1] - points[i][1]).toLong()
                    if (dx * ey == dy * ex) c++
                }
                if (c > best) best = c
            }
        }
        return best
    }
}
