class Solution {
    fun isPalindrome(s: String): Boolean {
        var l = 0
        var r = s.length - 1
        while (l < r) {
            if (!ok(s[l])) l++
            else if (!ok(s[r])) r--
            else {
                if (s[l].lowercaseChar() != s[r].lowercaseChar()) return false
                l++
                r--
            }
        }
        return true
    }

    private fun ok(c: Char) = c in 'a'..'z' || c in 'A'..'Z' || c in '0'..'9'
}
