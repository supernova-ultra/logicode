import java.util.PriorityQueue

class Solution {
    fun swimInWater(grid: Array<IntArray>): Int {
        val n = grid.size
        var best = 0
        val seen = Array(n) { BooleanArray(n) }
        val pq = PriorityQueue<IntArray>(compareBy { it[0] })
        pq.add(intArrayOf(grid[0][0], 0, 0))
        seen[0][0] = true
        val dirs = arrayOf(intArrayOf(1, 0), intArrayOf(-1, 0), intArrayOf(0, 1), intArrayOf(0, -1))
        while (pq.isNotEmpty()) {
            val c = pq.poll()
            best = maxOf(best, c[0])
            if (c[1] == n - 1 && c[2] == n - 1) return best
            for (d in dirs) {
                val x = c[1] + d[0]
                val y = c[2] + d[1]
                if (x in 0 until n && y in 0 until n && !seen[x][y]) {
                    seen[x][y] = true
                    pq.add(intArrayOf(grid[x][y], x, y))
                }
            }
        }
        return best
    }
}
