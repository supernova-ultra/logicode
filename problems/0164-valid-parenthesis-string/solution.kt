class Solution {
    fun checkValidString(s: String): Boolean {
        // Two stacks of indices: open brackets and stars; match ')' first with '(' then with '*'.
        val open = IntArray(s.length)
        val star = IntArray(s.length)
        var o = 0
        var st = 0
        for ((i, ch) in s.withIndex()) {
            when (ch) {
                '(' -> open[o++] = i
                '*' -> star[st++] = i
                else -> when {
                    o > 0 -> o--
                    st > 0 -> st--
                    else -> return false
                }
            }
        }
        // Remaining '(' each need a later '*'.
        while (o > 0) {
            if (st == 0 || star[st - 1] < open[o - 1]) return false
            o--
            st--
        }
        return true
    }
}
