class Solution {
    fun minimumSemesters(n: Int, relations: Array<IntArray>): Int {
        // Longest path in nodes via DFS with memo; grey nodes reveal a cycle.
        val out = Array(n + 1) { ArrayList<Int>() }
        for (r in relations) out[r[0]].add(r[1])
        val state = IntArray(n + 1)       // 0 = white, 1 = grey, 2 = black
        val depth = IntArray(n + 1)       // longest chain starting at v, in courses
        var cycle = false
        fun dfs(u: Int) {
            state[u] = 1
            var best = 1
            for (v in out[u]) {
                if (state[v] == 1) { cycle = true; return }
                if (state[v] == 0) dfs(v)
                if (cycle) return
                best = maxOf(best, depth[v] + 1)
            }
            depth[u] = best
            state[u] = 2
        }
        var ans = 0
        for (v in 1..n) {
            if (state[v] == 0) dfs(v)
            if (cycle) return -1
            ans = maxOf(ans, depth[v])
        }
        return ans
    }
}
