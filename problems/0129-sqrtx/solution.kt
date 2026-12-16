class Solution {
    fun mySqrt(x: Int): Int {
        var lo = 0L
        var hi = x.toLong()
        while (lo < hi) {
            val mid = (lo + hi + 1) / 2
            if (mid * mid <= x) lo = mid else hi = mid - 1
        }
        return lo.toInt()
    }
}
