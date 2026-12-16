class Solution {
    private var i = 0

    // Recursive descent: decodes until the matching ']' or the end.
    private fun decode(s: String): String {
        val sb = StringBuilder()
        while (i < s.length && s[i] != ']') {
            if (s[i].isDigit()) {
                var k = 0
                while (s[i].isDigit()) k = k * 10 + (s[i++] - '0')
                i++                                  // '['
                val inner = decode(s)
                i++                                  // ']'
                repeat(k) { sb.append(inner) }
            } else {
                sb.append(s[i++])
            }
        }
        return sb.toString()
    }

    fun decodeString(s: String): String {
        i = 0
        return decode(s)
    }
}
