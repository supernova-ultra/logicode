class Solution {
    fun jump(nums: IntArray): Int {
        var jumps = 0
        var end = 0
        var far = 0
        for (i in 0 until nums.size - 1) {
            far = maxOf(far, i + nums[i])
            if (i == end) {
                jumps++
                end = far
            }
        }
        return jumps
    }
}
