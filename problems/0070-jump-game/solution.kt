class Solution {
    fun canJump(nums: IntArray): Boolean {
        var far = 0
        for (i in nums.indices) {
            if (i > far) return false
            far = maxOf(far, i + nums[i])
            if (far >= nums.size - 1) return true
        }
        return true
    }
}
