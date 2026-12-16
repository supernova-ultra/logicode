class Solution {
    fun rob(nums: IntArray): Int {
        var prev2 = 0
        var prev1 = 0
        for (x in nums) {
            val cur = maxOf(prev1, prev2 + x)
            prev2 = prev1
            prev1 = cur
        }
        return prev1
    }
}
