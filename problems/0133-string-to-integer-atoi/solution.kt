class Solution {
    fun myAtoi(s: String): Int {
        var i = 0
        val n = s.length
        while (i < n && s[i] == ' ') i++
        var sign = 1L
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            if (s[i] == '-') sign = -1L
            i++
        }
        val limit = if (sign < 0) 2147483648L else 2147483647L
        var num = 0L
        while (i < n && s[i] in '0'..'9') {
            val d = s[i] - '0'
            if (num > (limit - d) / 10) return (sign * limit).toInt()
            num = num * 10 + d
            i++
        }
        return (sign * num).toInt()
    }
}
