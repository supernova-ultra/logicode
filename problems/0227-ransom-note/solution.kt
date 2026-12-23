class Solution {
    fun canConstruct(ransomNote: String, magazine: String): Boolean {
        val left = IntArray(26)
        for (c in magazine) left[c - 'a']++
        for (c in ransomNote) {
            if (left[c - 'a'] == 0) return false
            left[c - 'a']--
        }
        return true
    }
}
