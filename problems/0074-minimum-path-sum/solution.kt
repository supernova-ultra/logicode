class Solution {
    fun minPathSum(grid: Array<IntArray>): Int {
        val n = grid[0].size
        val row = IntArray(n)
        for (i in grid.indices) {
            for (j in 0 until n) {
                val v = grid[i][j]
                row[j] = when {
                    i == 0 && j == 0 -> v
                    i == 0 -> row[j - 1] + v
                    j == 0 -> row[j] + v
                    else -> minOf(row[j], row[j - 1]) + v
                }
            }
        }
        return row[n - 1]
    }
}
