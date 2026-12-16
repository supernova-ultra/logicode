class Solution {
    fun setZeroes(matrix: Array<IntArray>) {
        val m = matrix.size
        val n = matrix[0].size
        val firstRow = (0 until n).any { matrix[0][it] == 0 }
        val firstCol = (0 until m).any { matrix[it][0] == 0 }
        for (i in 1 until m)
            for (j in 1 until n)
                if (matrix[i][j] == 0) {
                    matrix[i][0] = 0
                    matrix[0][j] = 0
                }
        for (i in 1 until m)
            for (j in 1 until n)
                if (matrix[i][0] == 0 || matrix[0][j] == 0) matrix[i][j] = 0
        if (firstRow) for (j in 0 until n) matrix[0][j] = 0
        if (firstCol) for (i in 0 until m) matrix[i][0] = 0
    }
}
