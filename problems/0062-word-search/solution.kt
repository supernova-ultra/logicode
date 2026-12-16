class Solution {
    private lateinit var board: Array<CharArray>
    private lateinit var word: String

    fun exist(board: Array<CharArray>, word: String): Boolean {
        this.board = board
        val have = IntArray(128)
        val need = IntArray(128)
        for (row in board) for (c in row) have[c.code]++
        for (c in word) need[c.code]++
        for (c in 0 until 128) if (need[c] > have[c]) return false
        this.word = if (have[word.last().code] < have[word.first().code]) word.reversed() else word
        for (i in board.indices) {
            for (j in board[0].indices) {
                if (dfs(i, j, 0)) return true
            }
        }
        return false
    }

    private fun dfs(i: Int, j: Int, k: Int): Boolean {
        if (k == word.length) return true
        if (i < 0 || j < 0 || i >= board.size || j >= board[0].size || board[i][j] != word[k]) return false
        board[i][j] = '#'
        val found = dfs(i + 1, j, k + 1) || dfs(i - 1, j, k + 1) || dfs(i, j + 1, k + 1) || dfs(i, j - 1, k + 1)
        board[i][j] = word[k]
        return found
    }
}
