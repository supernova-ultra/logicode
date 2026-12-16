import java.util.PriorityQueue

class Solution {
    fun findCheapestPrice(n: Int, flights: Array<IntArray>, src: Int, dst: Int, k: Int): Int {
        // Dijkstra over (price, city, flights used); best[city][used] prunes repeated states.
        val adj = Array(n) { mutableListOf<IntArray>() }
        for (f in flights) adj[f[0]].add(intArrayOf(f[1], f[2]))
        val best = Array(n) { IntArray(k + 2) { Int.MAX_VALUE } }
        val pq = PriorityQueue<IntArray>(compareBy { it[0] })
        pq.add(intArrayOf(0, src, 0))
        best[src][0] = 0
        while (pq.isNotEmpty()) {
            val (cost, u, used) = pq.poll()
            if (u == dst) return cost
            if (used == k + 1 || cost > best[u][used]) continue
            for ((v, p) in adj[u]) {
                val nc = cost + p
                if (nc < best[v][used + 1]) {
                    best[v][used + 1] = nc
                    pq.add(intArrayOf(nc, v, used + 1))
                }
            }
        }
        return -1
    }
}
