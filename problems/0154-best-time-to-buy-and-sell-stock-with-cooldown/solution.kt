class Solution {
    fun maxProfit(prices: IntArray): Int {
        // dp over days: buy[i] — best with a share at the end of day i; sell[i] — best without one.
        val n = prices.size
        val buy = IntArray(n)
        val sell = IntArray(n)
        buy[0] = -prices[0]
        for (i in 1 until n) {
            val beforeCooldown = if (i >= 2) sell[i - 2] else 0
            buy[i] = maxOf(buy[i - 1], beforeCooldown - prices[i])
            sell[i] = maxOf(sell[i - 1], buy[i - 1] + prices[i])
        }
        return sell[n - 1]
    }
}
