class Solution {
    fun networkDelayTime(times: Array<IntArray>, n: Int, k: Int): Int {
        val adj = List(n + 1) { mutableListOf<IntArray>() }
        for (t in times) adj[t[0]].add(intArrayOf(t[1], t[2]))
        val dist = IntArray(n + 1) { Int.MAX_VALUE }
        dist[k] = 0
        val heap = PriorityQueue<IntArray>(compareBy { it[0] })
        heap.add(intArrayOf(0, k))
        while (heap.isNotEmpty()) {
            val (d, u) = heap.poll()
            if (d > dist[u]) continue
            for (e in adj[u]) {
                val v = e[0]
                val nd = d + e[1]
                if (nd < dist[v]) {
                    dist[v] = nd
                    heap.add(intArrayOf(nd, v))
                }
            }
        }
        var best = 0
        for (i in 1..n) {
            if (dist[i] == Int.MAX_VALUE) return -1
            best = maxOf(best, dist[i])
        }
        return best
    }
}
