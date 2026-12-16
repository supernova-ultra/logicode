class Solution {
    fun canCompleteCircuit(gas: IntArray, cost: IntArray): Int {
        var total = 0L
        var tank = 0L
        var start = 0
        for (i in gas.indices) {
            val d = gas[i] - cost[i]
            total += d
            tank += d
            if (tank < 0) {
                start = i + 1
                tank = 0
            }
        }
        return if (total < 0) -1 else start
    }
}
