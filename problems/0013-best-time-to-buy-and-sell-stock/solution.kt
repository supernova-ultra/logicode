class Solution {
    fun maxProfit(prices: IntArray): Int {
        var minPrice = Int.MAX_VALUE
        var best = 0
        for (p in prices) {
            minPrice = minOf(minPrice, p)
            best = maxOf(best, p - minPrice)
        }
        return best
    }
}
