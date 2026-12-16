class Solution {
    fun searchMatrix(matrix: Array<IntArray>, target: Int): Boolean {
        // Binary search in every row: O(m log n).
        for (row in matrix) {
            if (row[0] > target) break
            if (row.binarySearch(target) >= 0) return true
        }
        return false
    }
}
