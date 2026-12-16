class Solution {
    fun findMin(nums: IntArray): Int {
        var lo = 0
        var hi = nums.size - 1
        while (lo < hi) {
            val mid = lo + (hi - lo) / 2
            if (nums[mid] > nums[hi]) lo = mid + 1 else hi = mid
        }
        return nums[lo]
    }
}
