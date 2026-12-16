class Solution {
    fun countPaths(n: Int, roads: Array<IntArray>): Int {
        // Dense O(n²) Dijkstra on a matrix, then count over nodes in order of distance.
        val mod = 1_000_000_007L
        val w = Array(n) { LongArray(n) { -1L } }
        for (r in roads) { w[r[0]][r[1]] = r[2].toLong(); w[r[1]][r[0]] = r[2].toLong() }
        val dist = LongArray(n) { Long.MAX_VALUE }
        val done = BooleanArray(n)
        dist[0] = 0
        val order = ArrayList<Int>()
        repeat(n) {
            var u = -1
            for (v in 0 until n) if (!done[v] && dist[v] != Long.MAX_VALUE && (u == -1 || dist[v] < dist[u])) u = v
            if (u == -1) return@repeat
            done[u] = true
            order.add(u)
            for (v in 0 until n) if (w[u][v] >= 0 && dist[u] + w[u][v] < dist[v]) dist[v] = dist[u] + w[u][v]
        }
        val ways = LongArray(n)
        ways[0] = 1
        for (u in order) for (v in 0 until n)
            if (w[u][v] >= 0 && dist[u] + w[u][v] == dist[v]) ways[v] = (ways[v] + ways[u]) % mod
        return ways[n - 1].toInt()
    }
}
