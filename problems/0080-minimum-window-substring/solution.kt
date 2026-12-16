class Solution {
    fun minWindow(s: String, t: String): String {
        val need = IntArray(128)
        for (ch in t) need[ch.code]++
        var missing = t.length
        var bestLen = Int.MAX_VALUE
        var bestL = 0
        var l = 0
        for (r in s.indices) {
            val c = s[r].code
            if (need[c] > 0) missing--
            need[c]--
            while (missing == 0) {
                if (r - l + 1 < bestLen) {
                    bestLen = r - l + 1
                    bestL = l
                }
                val d = s[l++].code
                if (++need[d] > 0) missing++
            }
        }
        return if (bestLen == Int.MAX_VALUE) "" else s.substring(bestL, bestL + bestLen)
    }
}
