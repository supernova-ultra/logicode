class Solution {
    fun minCostClimbingStairs(cost: IntArray): Int {
        var a = 0
        var b = 0
        for (i in 2..cost.size) {
            val c = minOf(b + cost[i - 1], a + cost[i - 2])
            a = b
            b = c
        }
        return b
    }
}
