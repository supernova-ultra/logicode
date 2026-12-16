class Solution {
    fun minInterval(intervals: Array<IntArray>, queries: IntArray): IntArray {
        // "Painting": shortest intervals first; DSU jumps over queries that already have an answer.
        val q = queries.size
        val order = (0 until q).sortedBy { queries[it] }.toIntArray()
        val pos = IntArray(q) { queries[order[it]] }
        val res = IntArray(q) { -1 }               // by sorted position
        val next = IntArray(q + 1) { it }          // next unpainted sorted position at or after i
        fun find(x: Int): Int {
            var r = x
            while (next[r] != r) r = next[r]
            var c = x
            while (next[c] != r) { val t = next[c]; next[c] = r; c = t }
            return r
        }
        val byLen = intervals.sortedBy { it[1] - it[0] }
        for (iv in byLen) {
            // First sorted position with value >= left.
            var lo = 0
            var hi = q
            while (lo < hi) {
                val mid = (lo + hi) ushr 1
                if (pos[mid] < iv[0]) lo = mid + 1 else hi = mid
            }
            var p = find(lo)
            while (p < q && pos[p] <= iv[1]) {
                res[p] = iv[1] - iv[0] + 1
                next[p] = p + 1
                p = find(p + 1)
            }
        }
        val ans = IntArray(q)
        for (s in 0 until q) ans[order[s]] = res[s]
        return ans
    }
}
