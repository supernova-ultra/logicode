class Solution {
    fun uniquePaths(m: Int, n: Int): Int {
        val row = LongArray(n) { 1L }
        for (i in 1 until m) {
            for (j in 1 until n) row[j] += row[j - 1]
        }
        return row[n - 1].toInt()
    }
}
