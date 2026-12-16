class Solution {
    fun isValid(s: String): Boolean {
        val pair = mapOf(')' to '(', ']' to '[', '}' to '{')
        val stack = ArrayDeque<Char>()
        for (c in s) {
            val open = pair[c]
            if (open == null) {
                stack.addLast(c)
            } else {
                if (stack.isEmpty() || stack.removeLast() != open) return false
            }
        }
        return stack.isEmpty()
    }
}
