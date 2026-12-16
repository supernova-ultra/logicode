class Solution {
    fun maximalSquare(matrix: Array<CharArray>): Int {
        val n = matrix[0].size
        val side = IntArray(n + 1)
        var best = 0
        for (row in matrix) {
            var diag = 0
            for (j in 0 until n) {
                val up = side[j + 1]
                if (row[j] == '1') {
                    side[j + 1] = 1 + minOf(up, side[j], diag)
                    best = maxOf(best, side[j + 1])
                } else {
                    side[j + 1] = 0
                }
                diag = up
            }
        }
        return best * best
    }
}
