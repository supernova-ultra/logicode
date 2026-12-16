class Solution {
    fun minFallingPathSum(matrix: Array<IntArray>): Int {
        // Bottom-up: from the last row towards the first.
        val n = matrix.size
        var below = matrix[n - 1].copyOf()
        for (r in n - 2 downTo 0) {
            val cur = IntArray(n)
            for (c in 0 until n) {
                var best = below[c]
                if (c > 0) best = minOf(best, below[c - 1])
                if (c + 1 < n) best = minOf(best, below[c + 1])
                cur[c] = matrix[r][c] + best
            }
            below = cur
        }
        return below.min()
    }
}
