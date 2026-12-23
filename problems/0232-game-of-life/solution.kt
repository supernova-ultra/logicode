class Solution {
    fun gameOfLife(board: Array<IntArray>): Array<IntArray> {
        val m = board.size
        val n = board[0].size
        return Array(m) { r ->
            IntArray(n) { c ->
                var k = -board[r][c]                // the cell itself is not its neighbour
                for (x in maxOf(r - 1, 0)..minOf(r + 1, m - 1)) {
                    for (y in maxOf(c - 1, 0)..minOf(c + 1, n - 1)) k += board[x][y]
                }
                if (k == 3 || k == 2 && board[r][c] == 1) 1 else 0
            }
        }
    }
}
