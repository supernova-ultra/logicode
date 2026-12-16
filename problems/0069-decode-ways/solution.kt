class Solution {
    fun numDecodings(s: String): Int {
        var prev2 = 1
        var prev1 = if (s[0] != '0') 1 else 0
        for (i in 2..s.length) {
            var cur = if (s[i - 1] != '0') prev1 else 0
            val two = (s[i - 2] - '0') * 10 + (s[i - 1] - '0')
            if (two in 10..26) cur += prev2
            prev2 = prev1
            prev1 = cur
        }
        return prev1
    }
}
