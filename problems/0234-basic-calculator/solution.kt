class Solution {
    fun calculate(s: String): Int {
        var result = 0
        var sign = 1
        var number = 0
        val stack = ArrayDeque<Pair<Int, Int>>()
        for (c in s) {
            when (c) {
                in '0'..'9' -> number = number * 10 + (c - '0')
                '+', '-' -> {
                    result += sign * number
                    number = 0
                    sign = if (c == '+') 1 else -1
                }
                '(' -> {
                    stack.addLast(result to sign)
                    result = 0
                    sign = 1
                }
                ')' -> {
                    result += sign * number
                    number = 0
                    val (before, outer) = stack.removeLast()
                    result = before + outer * result
                    sign = 1
                }
            }
        }
        return result + sign * number
    }
}
