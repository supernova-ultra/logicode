class Solution {
    fun dailyTemperatures(temperatures: IntArray): IntArray {
        val n = temperatures.size
        val answer = IntArray(n)
        val stack = IntArray(n)
        var size = 0
        for (i in 0 until n) {
            while (size > 0 && temperatures[stack[size - 1]] < temperatures[i]) {
                val j = stack[--size]
                answer[j] = i - j
            }
            stack[size++] = i
        }
        return answer
    }
}
