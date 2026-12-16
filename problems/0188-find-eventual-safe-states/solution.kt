class Solution {
    fun eventualSafeNodes(graph: Array<IntArray>): IntArray {
        // Iterative three-colour DFS: 0 = white, 1 = grey (on the path), 2 = safe, 3 = unsafe.
        val n = graph.size
        val color = IntArray(n)
        val edge = IntArray(n)
        val stack = IntArray(n)
        for (s in 0 until n) {
            if (color[s] != 0) continue
            var top = 0
            stack[top++] = s
            color[s] = 1
            while (top > 0) {
                val u = stack[top - 1]
                if (edge[u] < graph[u].size) {
                    val v = graph[u][edge[u]++]
                    when (color[v]) {
                        0 -> { color[v] = 1; stack[top++] = v }
                        1, 3 -> {                      // a cycle or an unsafe node: the whole path is unsafe
                            while (top > 0) color[stack[--top]] = 3
                        }
                    }
                } else {
                    color[u] = 2
                    top--
                }
            }
        }
        return (0 until n).filter { color[it] == 2 }.toIntArray()
    }
}
