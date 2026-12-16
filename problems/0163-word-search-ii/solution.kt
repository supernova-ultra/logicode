class Solution {
    private class Node {
        val next = arrayOfNulls<Node>(26)
        var word: String? = null
        var children = 0
    }

    private lateinit var board: Array<CharArray>
    private val found = mutableListOf<String>()

    fun findWords(board: Array<CharArray>, words: Array<String>): Array<String> {
        this.board = board
        val root = Node()
        for (w in words) {
            var node = root
            for (ch in w) {
                val c = ch - 'a'
                if (node.next[c] == null) {
                    node.next[c] = Node()
                    node.children++
                }
                node = node.next[c]!!
            }
            node.word = w
        }
        for (i in board.indices) for (j in board[0].indices) {
            if (root.next[board[i][j] - 'a'] != null) dfs(i, j, root)
        }
        return found.toTypedArray()
    }

    private fun dfs(i: Int, j: Int, parent: Node) {
        val ch = board[i][j]
        val node = parent.next[ch - 'a']!!
        node.word?.let {
            found.add(it)
            node.word = null
        }
        board[i][j] = '#'
        for ((dx, dy) in listOf(1 to 0, -1 to 0, 0 to 1, 0 to -1)) {
            val x = i + dx
            val y = j + dy
            if (x in board.indices && y in board[0].indices && board[x][y] != '#' && node.next[board[x][y] - 'a'] != null) {
                dfs(x, y, node)
            }
        }
        board[i][j] = ch
        if (node.children == 0 && node.word == null) {
            parent.next[ch - 'a'] = null
            parent.children--
        }
    }
}
