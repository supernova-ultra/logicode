class Solution {
    fun splitArray(nums: IntArray, k: Int): Int {
        fun parts(limit: Int): Int {
            var count = 1
            var cur = 0
            for (x in nums) {
                if (cur + x > limit) {
                    count++
                    cur = 0
                }
                cur += x
            }
            return count
        }

        var lo = 0
        var hi = 0
        for (x in nums) {
            lo = maxOf(lo, x)
            hi += x
        }
        while (lo < hi) {
            val mid = lo + (hi - lo) / 2
            if (parts(mid) <= k) hi = mid else lo = mid + 1
        }
        return lo
    }
}
