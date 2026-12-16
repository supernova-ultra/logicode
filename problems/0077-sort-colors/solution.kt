class Solution {
    fun sortColors(nums: IntArray) {
        var low = 0
        var mid = 0
        var high = nums.size - 1
        while (mid <= high) {
            when (nums[mid]) {
                0 -> {
                    nums[mid] = nums[low].also { nums[low] = nums[mid] }
                    low++
                    mid++
                }
                1 -> mid++
                else -> {
                    nums[mid] = nums[high].also { nums[high] = nums[mid] }
                    high--
                }
            }
        }
    }
}
