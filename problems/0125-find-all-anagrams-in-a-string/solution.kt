class Solution {
    private val need = IntArray(26)
    private val have = IntArray(26)
    private var matched = 0

    fun findAnagrams(s: String, p: String): IntArray {
        val m = p.length
        val out = ArrayList<Int>()
        for (c in p) need[c - 'a']++
        matched = need.count { it == 0 }
        for (r in s.indices) {
            change(s[r] - 'a', 1)
            if (r >= m) change(s[r - m] - 'a', -1)
            if (matched == 26) out.add(r - m + 1)
        }
        return out.toIntArray()
    }

    private fun change(k: Int, d: Int) {
        if (have[k] == need[k]) matched--
        have[k] += d
        if (have[k] == need[k]) matched++
    }
}
