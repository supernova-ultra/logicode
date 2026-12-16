class Solution {
    fun validTree(n: Int, edges: Array<IntArray>): Boolean {
        // Edge count, then a DFS from node 0 must reach every node.
        if (edges.size != n - 1) return false
        val adj = Array(n) { mutableListOf<Int>() }
        for ((a, b) in edges) {
            adj[a].add(b)
            adj[b].add(a)
        }
        val seen = BooleanArray(n)
        val stack = ArrayDeque<Int>()
        stack.addLast(0)
        seen[0] = true
        var reached = 1
        while (stack.isNotEmpty()) {
            val u = stack.removeLast()
            for (v in adj[u]) {
                if (!seen[v]) {
                    seen[v] = true
                    reached++
                    stack.addLast(v)
                }
            }
        }
        return reached == n
    }
}
