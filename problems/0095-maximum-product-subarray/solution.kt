class Solution {
    fun maxProduct(nums: IntArray): Int {
        var hi = nums[0]
        var lo = nums[0]
        var best = nums[0]
        for (i in 1 until nums.size) {
            val x = nums[i]
            val a = hi * x
            val b = lo * x
            hi = maxOf(x, a, b)
            lo = minOf(x, a, b)
            best = maxOf(best, hi)
        }
        return best
    }
}
