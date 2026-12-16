class Solution {
    fun nextGreaterElements(nums: IntArray): IntArray {
        // Right to left over two rounds; the stack keeps candidate values.
        val n = nums.size
        val ans = IntArray(n) { -1 }
        val stack = IntArray(2 * n)
        var top = 0
        for (j in 2 * n - 1 downTo 0) {
            val x = nums[j % n]
            while (top > 0 && stack[top - 1] <= x) top--
            if (j < n && top > 0) ans[j] = stack[top - 1]
            stack[top++] = x
        }
        return ans
    }
}
