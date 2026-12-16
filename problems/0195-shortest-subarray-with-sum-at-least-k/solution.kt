class Solution {
    fun shortestSubarray(nums: IntArray, k: Int): Int {
        // Increasing stack of prefix minima + binary search for the latest start that works.
        val n = nums.size
        val p = LongArray(n + 1)
        for (i in 0 until n) p[i + 1] = p[i] + nums[i]
        val st = IntArray(n + 1)
        var size = 0
        var best = n + 1
        for (j in 0..n) {
            // Find the largest stacked i with p[i] <= p[j] − k (stack values increase).
            var lo = 0
            var hi = size - 1
            var found = -1
            while (lo <= hi) {
                val mid = (lo + hi) / 2
                if (p[st[mid]] <= p[j] - k) { found = mid; lo = mid + 1 } else hi = mid - 1
            }
            if (found >= 0) best = minOf(best, j - st[found])
            while (size > 0 && p[st[size - 1]] >= p[j]) size--
            st[size++] = j
        }
        return if (best <= n) best else -1
    }
}
