class Solution {
    fun longestCommonPrefix(strs: Array<String>): String {
        val first = strs[0]
        for (i in first.indices) {
            for (s in strs) {
                if (i == s.length || s[i] != first[i]) return first.substring(0, i)
            }
        }
        return first
    }
}
