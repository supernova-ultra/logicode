class Solution {
    fun partitionLabels(s: String): IntArray {
        val last = IntArray(26)
        s.forEachIndexed { i, c -> last[c - 'a'] = i }
        val out = mutableListOf<Int>()
        var start = 0
        var end = 0
        for (i in s.indices) {
            end = maxOf(end, last[s[i] - 'a'])
            if (i == end) {
                out.add(end - start + 1)
                start = i + 1
            }
        }
        return out.toIntArray()
    }
}
