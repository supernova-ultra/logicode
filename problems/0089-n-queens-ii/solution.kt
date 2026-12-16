class Solution {
    fun totalNQueens(n: Int): Int {
        val cols = BooleanArray(n)
        val diag1 = BooleanArray(2 * n)
        val diag2 = BooleanArray(2 * n)
        fun place(r: Int): Int {
            if (r == n) return 1
            var count = 0
            for (c in 0 until n) {
                if (cols[c] || diag1[r - c + n - 1] || diag2[r + c]) continue
                cols[c] = true; diag1[r - c + n - 1] = true; diag2[r + c] = true
                count += place(r + 1)
                cols[c] = false; diag1[r - c + n - 1] = false; diag2[r + c] = false
            }
            return count
        }
        return place(0)
    }
}
