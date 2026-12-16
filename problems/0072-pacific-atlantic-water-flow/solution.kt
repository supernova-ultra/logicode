class Solution {
    fun pacificAtlantic(heights: Array<IntArray>): List<List<Int>> {
        val m = heights.size
        val n = heights[0].size
        fun climb(starts: List<Pair<Int, Int>>): Array<BooleanArray> {
            val seen = Array(m) { BooleanArray(n) }
            val q = ArrayDeque<Pair<Int, Int>>()
            for ((r, c) in starts) {
                if (!seen[r][c]) {
                    seen[r][c] = true
                    q.addLast(r to c)
                }
            }
            val dr = intArrayOf(1, -1, 0, 0)
            val dc = intArrayOf(0, 0, 1, -1)
            while (q.isNotEmpty()) {
                val (r, c) = q.removeFirst()
                for (k in 0 until 4) {
                    val nr = r + dr[k]
                    val nc = c + dc[k]
                    if (nr in 0 until m && nc in 0 until n && !seen[nr][nc] && heights[nr][nc] >= heights[r][c]) {
                        seen[nr][nc] = true
                        q.addLast(nr to nc)
                    }
                }
            }
            return seen
        }
        val pac = climb((0 until n).map { 0 to it } + (0 until m).map { it to 0 })
        val atl = climb((0 until n).map { m - 1 to it } + (0 until m).map { it to n - 1 })
        val out = mutableListOf<List<Int>>()
        for (r in 0 until m) for (c in 0 until n) if (pac[r][c] && atl[r][c]) out.add(listOf(r, c))
        return out
    }
}
