class Solution {
    fun rob(nums: IntArray): Int {
        val n = nums.size
        if (n == 1) return nums[0]
        return maxOf(line(nums, 0, n - 1), line(nums, 1, n))
    }

    private fun line(nums: IntArray, lo: Int, hi: Int): Int {
        var take = 0
        var skip = 0
        for (i in lo until hi) {
            val t = skip + nums[i]
            skip = maxOf(take, skip)
            take = t
        }
        return maxOf(take, skip)
    }
}
