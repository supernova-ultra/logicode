class Solution {
    fun shortestPathBinaryMatrix(grid: Array<IntArray>): Int {
        val n = grid.size
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1
        val dist = Array(n) { IntArray(n) }
        val queue = ArrayDeque<Int>()
        queue.addLast(0)
        dist[0][0] = 1
        while (queue.isNotEmpty()) {
            val cell = queue.removeFirst()
            val i = cell / n
            val j = cell % n
            if (i == n - 1 && j == n - 1) return dist[i][j]
            for (x in i - 1..i + 1) for (y in j - 1..j + 1) {
                if (x in 0 until n && y in 0 until n && grid[x][y] == 0 && dist[x][y] == 0) {
                    dist[x][y] = dist[i][j] + 1
                    queue.addLast(x * n + y)
                }
            }
        }
        return -1
    }
}
