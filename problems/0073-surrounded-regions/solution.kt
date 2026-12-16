class Solution {
    fun solve(board: Array<CharArray>) {
        val m = board.size
        val n = board[0].size
        val q = ArrayDeque<Int>()
        for (r in 0 until m) {
            for (c in 0 until n) {
                if ((r == 0 || r == m - 1 || c == 0 || c == n - 1) && board[r][c] == 'O') {
                    board[r][c] = '#'
                    q.addLast(r * n + c)
                }
            }
        }
        val dr = intArrayOf(1, -1, 0, 0)
        val dc = intArrayOf(0, 0, 1, -1)
        while (q.isNotEmpty()) {
            val p = q.removeFirst()
            val r = p / n
            val c = p % n
            for (k in 0 until 4) {
                val nr = r + dr[k]
                val nc = c + dc[k]
                if (nr in 0 until m && nc in 0 until n && board[nr][nc] == 'O') {
                    board[nr][nc] = '#'
                    q.addLast(nr * n + nc)
                }
            }
        }
        for (row in board) {
            for (c in 0 until n) row[c] = if (row[c] == '#') 'O' else 'X'
        }
    }
}
