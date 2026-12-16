class Solution {
    fun minEatingSpeed(piles: IntArray, h: Int): Int {
        var lo = 1
        var hi = piles.max()
        while (lo < hi) {
            val mid = lo + (hi - lo) / 2
            var hours = 0L
            for (p in piles) hours += (p + mid.toLong() - 1) / mid
            if (hours <= h) hi = mid else lo = mid + 1
        }
        return lo
    }
}
