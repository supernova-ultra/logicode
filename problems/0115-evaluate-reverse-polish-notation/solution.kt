class Solution {
    fun evalRPN(tokens: Array<String>): Int {
        val st = IntArray(tokens.size)
        var top = 0
        for (t in tokens) {
            when (t) {
                "+", "-", "*", "/" -> {
                    val b = st[--top]
                    val a = st[--top]
                    st[top++] = when (t) {
                        "+" -> a + b
                        "-" -> a - b
                        "*" -> a * b
                        else -> a / b
                    }
                }
                else -> st[top++] = t.toInt()
            }
        }
        return st[0]
    }
}
