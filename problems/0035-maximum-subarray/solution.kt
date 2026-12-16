class Solution {
    fun maxSubArray(nums: IntArray): Int {
        var cur = nums[0]
        var best = nums[0]
        for (i in 1 until nums.size) {
            cur = maxOf(nums[i], cur + nums[i])
            best = maxOf(best, cur)
        }
        return best
    }
}
