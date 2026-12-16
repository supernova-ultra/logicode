class Solution {
    fun findMax(nums: IntArray): Int {
        var best = nums[0]
        for (x in nums) {
            if (x > best) {
                best = x
            }
        }
        return best
    }
}
