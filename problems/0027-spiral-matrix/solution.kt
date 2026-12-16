class Solution {
    fun spiralOrder(matrix: Array<IntArray>): List<Int> {
        var top = 0
        var bottom = matrix.size - 1
        var left = 0
        var right = matrix[0].size - 1
        val out = mutableListOf<Int>()
        while (top <= bottom && left <= right) {
            for (j in left..right) out.add(matrix[top][j])
            top++
            for (i in top..bottom) out.add(matrix[i][right])
            right--
            if (top <= bottom) {
                for (j in right downTo left) out.add(matrix[bottom][j])
                bottom--
            }
            if (left <= right) {
                for (i in bottom downTo top) out.add(matrix[i][left])
                left++
            }
        }
        return out
    }
}
