class Solution {
    private lateinit var parent: IntArray

    private fun find(start: Int): Int {
        var root = start
        while (parent[root] != root) root = parent[root]
        var x = start
        while (parent[x] != root) {
            val next = parent[x]
            parent[x] = root
            x = next
        }
        return root
    }

    fun findRedundantConnection(edges: Array<IntArray>): IntArray {
        parent = IntArray(edges.size + 1) { it }
        for (e in edges) {
            val ra = find(e[0])
            val rb = find(e[1])
            if (ra == rb) return e
            parent[ra] = rb
        }
        return IntArray(0)
    }
}
