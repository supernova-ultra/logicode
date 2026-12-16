class Solution {
    fun searchMatrix(matrix: Array<IntArray>, target: Int): Boolean {
        val m = matrix.size
        val n = matrix[0].size
        var lo = 0
        var hi = m * n - 1
        while (lo <= hi) {
            val mid = (lo + hi) / 2
            val v = matrix[mid / n][mid % n]
            if (v == target) return true
            if (v < target) lo = mid + 1 else hi = mid - 1
        }
        return false
    }
}
