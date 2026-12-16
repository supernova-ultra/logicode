class Solution {
    fun generateParenthesis(n: Int): Array<String> {
        val out = ArrayList<String>()
        val cur = StringBuilder()
        fun go(open: Int, close: Int) {
            if (cur.length == 2 * n) {
                out.add(cur.toString())
                return
            }
            if (open < n) {
                cur.append('(')
                go(open + 1, close)
                cur.deleteCharAt(cur.length - 1)
            }
            if (close < open) {
                cur.append(')')
                go(open, close + 1)
                cur.deleteCharAt(cur.length - 1)
            }
        }
        go(0, 0)
        return out.toTypedArray()
    }
}
