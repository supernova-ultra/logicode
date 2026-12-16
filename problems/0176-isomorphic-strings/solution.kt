class Solution {
    fun isIsomorphic(s: String, t: String): Boolean {
        // Two strings are isomorphic when every position sees the same "first seen at" index in both.
        val firstS = IntArray(128) { -1 }
        val firstT = IntArray(128) { -1 }
        for (i in s.indices) {
            val a = s[i].code
            val b = t[i].code
            if (firstS[a] != firstT[b]) return false
            if (firstS[a] == -1) {
                firstS[a] = i
                firstT[b] = i
            }
        }
        return true
    }
}
