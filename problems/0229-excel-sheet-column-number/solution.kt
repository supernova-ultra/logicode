class Solution {
    fun titleToNumber(columnTitle: String): Int {
        var n = 0
        for (c in columnTitle) {
            n = n * 26 + (c - 'A' + 1)
        }
        return n
    }
}
