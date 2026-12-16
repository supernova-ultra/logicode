class Solution {
    fun minDays(bloomDay: IntArray, m: Int, k: Int): Int {
        if (m.toLong() * k > bloomDay.size) return -1
        // Binary search over the distinct days only (sorted), checking each candidate in O(n).
        val days = bloomDay.distinct().sorted()
        var lo = 0
        var hi = days.size - 1
        while (lo < hi) {
            val mid = (lo + hi) / 2
            var bouquets = 0
            var run = 0
            for (b in bloomDay) {
                if (b <= days[mid]) {
                    run++
                    if (run == k) { bouquets++; run = 0 }
                } else run = 0
            }
            if (bouquets >= m) hi = mid else lo = mid + 1
        }
        return days[lo]
    }
}
