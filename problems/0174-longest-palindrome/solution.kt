class Solution {
    fun longestPalindrome(s: String): Int {
        // A set of letters still waiting for a pair.
        val single = HashSet<Char>()
        var pairs = 0
        for (ch in s) {
            if (!single.remove(ch)) single.add(ch) else pairs++
        }
        return pairs * 2 + if (single.isEmpty()) 0 else 1
    }
}
