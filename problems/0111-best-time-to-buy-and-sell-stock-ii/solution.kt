class Solution {
    fun maxProfit(prices: IntArray): Int {
        var profit = 0
        for (i in 1 until prices.size) profit += maxOf(0, prices[i] - prices[i - 1])
        return profit
    }
}
