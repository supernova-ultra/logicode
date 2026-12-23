class Solution {
    fun runningSum(nums: IntArray): IntArray {
        val result = IntArray(nums.size)
        var sum = 0
        for (i in nums.indices) {
            sum += nums[i]
            result[i] = sum
        }
        return result
    }
}
