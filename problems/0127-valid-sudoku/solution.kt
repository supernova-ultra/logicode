class Solution {
    fun isValidSudoku(board: Array<CharArray>): Boolean {
        val row = Array(9) { BooleanArray(10) }
        val col = Array(9) { BooleanArray(10) }
        val box = Array(9) { BooleanArray(10) }
        for (i in 0 until 9) {
            for (j in 0 until 9) {
                val c = board[i][j]
                if (c == '.') continue
                val d = c - '0'
                val b = (i / 3) * 3 + j / 3
                if (row[i][d] || col[j][d] || box[b][d]) return false
                row[i][d] = true
                col[j][d] = true
                box[b][d] = true
            }
        }
        return true
    }
}
