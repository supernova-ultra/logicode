class Solution {
    fun minCostConnectPoints(points: Array<IntArray>): Int {
        // Kruskal: all edges sorted by cost, joined with Union-Find.
        val n = points.size
        val m = n * (n - 1) / 2
        val cost = IntArray(m)
        val from = IntArray(m)
        val to = IntArray(m)
        var k = 0
        for (i in 0 until n) for (j in i + 1 until n) {
            cost[k] = Math.abs(points[i][0] - points[j][0]) + Math.abs(points[i][1] - points[j][1])
            from[k] = i
            to[k] = j
            k++
        }
        val order = (0 until m).sortedBy { cost[it] }
        val parent = IntArray(n) { it }
        fun find(x: Int): Int {
            var a = x
            while (parent[a] != a) {
                parent[a] = parent[parent[a]]
                a = parent[a]
            }
            return a
        }
        var total = 0L
        var joined = 0
        for (e in order) {
            if (joined == n - 1) break
            val a = find(from[e])
            val b = find(to[e])
            if (a != b) {
                parent[a] = b
                total += cost[e]
                joined++
            }
        }
        return total.toInt()
    }
}
