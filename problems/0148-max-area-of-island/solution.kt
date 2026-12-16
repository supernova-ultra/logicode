class Solution {
    fun maxAreaOfIsland(grid: Array<IntArray>): Int {
        // Union-Find over land cells; the answer is the largest set size.
        val m = grid.size
        val n = grid[0].size
        val parent = IntArray(m * n) { it }
        val size = IntArray(m * n) { 1 }
        fun find(x: Int): Int {
            var a = x
            while (parent[a] != a) {
                parent[a] = parent[parent[a]]
                a = parent[a]
            }
            return a
        }
        fun union(a: Int, b: Int) {
            var ra = find(a)
            var rb = find(b)
            if (ra == rb) return
            if (size[ra] < size[rb]) ra = rb.also { rb = ra }
            parent[rb] = ra
            size[ra] += size[rb]
        }
        var best = 0
        for (i in 0 until m) for (j in 0 until n) {
            if (grid[i][j] != 1) continue
            if (i > 0 && grid[i - 1][j] == 1) union(i * n + j, (i - 1) * n + j)
            if (j > 0 && grid[i][j - 1] == 1) union(i * n + j, i * n + j - 1)
        }
        for (i in 0 until m) for (j in 0 until n) {
            if (grid[i][j] == 1) best = maxOf(best, size[find(i * n + j)])
        }
        return best
    }
}
