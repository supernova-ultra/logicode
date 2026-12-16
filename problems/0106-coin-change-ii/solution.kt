class Solution {
    fun change(amount: Int, coins: IntArray): Int {
        val ways = IntArray(amount + 1)
        ways[0] = 1
        for (c in coins) {
            for (s in c..amount) ways[s] += ways[s - c]
        }
        return ways[amount]
    }
}
