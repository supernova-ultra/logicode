class Solution {
    fun moveZeroes(nums: IntArray) {
        var write = 0
        for (read in nums.indices) {
            if (nums[read] != 0) {
                val tmp = nums[read]
                nums[read] = nums[write]
                nums[write] = tmp
                write++
            }
        }
    }
}
