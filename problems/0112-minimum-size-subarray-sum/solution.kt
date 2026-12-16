class Solution {
    fun minSubArrayLen(target: Int, nums: IntArray): Int {
        val n = nums.size
        var best = n + 1
        var l = 0
        var total = 0L
        for (r in 0 until n) {
            total += nums[r]
            while (total >= target) {
                best = minOf(best, r - l + 1)
                total -= nums[l++]
            }
        }
        return if (best <= n) best else 0
    }
}
