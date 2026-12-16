class Solution {
    fun longestValidParentheses(s: String): Int {
        val stack = IntArray(s.length + 1)
        var size = 0
        var best = 0
        stack[size++] = -1
        for (i in s.indices) {
            if (s[i] == '(') {
                stack[size++] = i
            } else {
                size--
                if (size == 0) stack[size++] = i else best = maxOf(best, i - stack[size - 1])
            }
        }
        return best
    }
}
