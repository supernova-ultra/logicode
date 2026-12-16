class Solution {
    fun longestIncreasingPath(matrix: Array<IntArray>): Int {
        // Kahn's topological sort: peel layers of cells with no larger neighbour pointing in.
        val m = matrix.size
        val n = matrix[0].size
        val dx = intArrayOf(1, -1, 0, 0)
        val dy = intArrayOf(0, 0, 1, -1)
        val indeg = IntArray(m * n)
        for (i in 0 until m) for (j in 0 until n) for (d in 0 until 4) {
            val x = i + dx[d]
            val y = j + dy[d]
            if (x in 0 until m && y in 0 until n && matrix[x][y] < matrix[i][j]) indeg[i * n + j]++
        }
        var layer = (0 until m * n).filter { indeg[it] == 0 }.toIntArray()
        var layers = 0
        while (layer.isNotEmpty()) {
            layers++
            val next = ArrayList<Int>()
            for (cell in layer) {
                val i = cell / n
                val j = cell % n
                for (d in 0 until 4) {
                    val x = i + dx[d]
                    val y = j + dy[d]
                    if (x in 0 until m && y in 0 until n && matrix[x][y] > matrix[i][j]) {
                        if (--indeg[x * n + y] == 0) next.add(x * n + y)
                    }
                }
            }
            layer = next.toIntArray()
        }
        return layers
    }
}
