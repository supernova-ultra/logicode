class Solution {
    fun minCost(n: Int, cuts: IntArray): Int {
        // Top-down memoized recursion over (left point, right point).
        val c = IntArray(cuts.size + 2)
        val sorted = cuts.sorted()
        for (i in sorted.indices) c[i + 1] = sorted[i]
        c[c.size - 1] = n
        val m = c.size
        val memo = Array(m) { LongArray(m) { -1L } }
        fun cost(i: Int, j: Int): Long {
            if (j - i < 2) return 0L
            if (memo[i][j] >= 0) return memo[i][j]
            var best = Long.MAX_VALUE
            for (k in i + 1 until j) best = minOf(best, cost(i, k) + cost(k, j))
            memo[i][j] = best + c[j] - c[i]
            return memo[i][j]
        }
        return cost(0, m - 1).toInt()
    }
}
