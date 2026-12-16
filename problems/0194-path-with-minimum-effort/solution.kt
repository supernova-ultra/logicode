class Solution {
    fun minimumEffortPath(heights: Array<IntArray>): Int {
        // Binary search on the effort + BFS using only edges with difference <= e.
        val R = heights.size
        val C = heights[0].size
        val dr = intArrayOf(1, -1, 0, 0)
        val dc = intArrayOf(0, 0, 1, -1)
        val seen = BooleanArray(R * C)
        val queue = IntArray(R * C)
        fun reachable(e: Int): Boolean {
            seen.fill(false)
            var head = 0
            var tail = 0
            queue[tail++] = 0
            seen[0] = true
            while (head < tail) {
                val u = queue[head++]
                if (u == R * C - 1) return true
                val r = u / C
                val c = u % C
                for (k in 0 until 4) {
                    val nr = r + dr[k]
                    val nc = c + dc[k]
                    if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue
                    val v = nr * C + nc
                    if (!seen[v] && Math.abs(heights[nr][nc] - heights[r][c]) <= e) {
                        seen[v] = true
                        queue[tail++] = v
                    }
                }
            }
            return false
        }
        var lo = 0
        var hi = 1_000_000
        while (lo < hi) {
            val mid = (lo + hi) / 2
            if (reachable(mid)) hi = mid else lo = mid + 1
        }
        return lo
    }
}
