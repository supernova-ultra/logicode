class Solution {
    fun nextPermutation(nums: IntArray) {
        val n = nums.size
        var i = n - 2
        while (i >= 0 && nums[i] >= nums[i + 1]) i--
        if (i >= 0) {
            var j = n - 1
            while (nums[j] <= nums[i]) j--
            nums[i] = nums[j].also { nums[j] = nums[i] }
        }
        nums.reverse(i + 1, n)
    }
}
