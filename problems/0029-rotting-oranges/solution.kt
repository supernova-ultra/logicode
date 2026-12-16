class Solution {
    fun orangesRotting(grid: Array<IntArray>): Int {
        val m = grid.size
        val n = grid[0].size
        val queue = ArrayDeque<IntArray>()
        var fresh = 0
        for (i in 0 until m) {
            for (j in 0 until n) {
                if (grid[i][j] == 2) queue.add(intArrayOf(i, j))
                else if (grid[i][j] == 1) fresh++
            }
        }
        val dirs = arrayOf(intArrayOf(1, 0), intArrayOf(-1, 0), intArrayOf(0, 1), intArrayOf(0, -1))
        var minutes = 0
        while (queue.isNotEmpty() && fresh > 0) {
            repeat(queue.size) {
                val c = queue.removeFirst()
                for (d in dirs) {
                    val x = c[0] + d[0]
                    val y = c[1] + d[1]
                    if (x in 0 until m && y in 0 until n && grid[x][y] == 1) {
                        grid[x][y] = 2
                        fresh--
                        queue.add(intArrayOf(x, y))
                    }
                }
            }
            minutes++
        }
        return if (fresh == 0) minutes else -1
    }
}
