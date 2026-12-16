class Solution {
    fun countComponents(n: Int, edges: Array<IntArray>): Int {
        // BFS from every unvisited node.
        val adj = Array(n) { mutableListOf<Int>() }
        for ((a, b) in edges) {
            adj[a].add(b)
            adj[b].add(a)
        }
        val seen = BooleanArray(n)
        val queue = IntArray(n)
        var count = 0
        for (s in 0 until n) {
            if (seen[s]) continue
            count++
            var head = 0
            var tail = 0
            queue[tail++] = s
            seen[s] = true
            while (head < tail) {
                val u = queue[head++]
                for (v in adj[u]) {
                    if (!seen[v]) {
                        seen[v] = true
                        queue[tail++] = v
                    }
                }
            }
        }
        return count
    }
}
