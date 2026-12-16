class Solution {
    fun missingNumber(nums: IntArray): Int {
        val n = nums.size.toLong()
        var sum = 0L
        for (v in nums) sum += v
        return (n * (n + 1) / 2 - sum).toInt()
    }
}
