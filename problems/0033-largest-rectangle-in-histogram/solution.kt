class Solution {
    fun largestRectangleArea(heights: IntArray): Int {
        val n = heights.size
        val stack = IntArray(n + 1)
        var size = 0
        var best = 0
        for (i in 0..n) {
            val h = if (i < n) heights[i] else 0
            while (size > 0 && heights[stack[size - 1]] > h) {
                val top = stack[--size]
                val width = if (size == 0) i else i - stack[size - 1] - 1
                best = maxOf(best, heights[top] * width)
            }
            stack[size++] = i
        }
        return best
    }
}
