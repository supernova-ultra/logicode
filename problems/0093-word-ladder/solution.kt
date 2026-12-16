class Solution {
    fun ladderLength(beginWord: String, endWord: String, wordList: Array<String>): Int {
        val words = wordList.toHashSet()
        if (endWord !in words) return 0
        words.remove(beginWord)
        var level = listOf(beginWord)
        var steps = 1
        while (level.isNotEmpty()) {
            val next = mutableListOf<String>()
            for (w in level) {
                val cs = w.toCharArray()
                for (i in cs.indices) {
                    val orig = cs[i]
                    for (ch in 'a'..'z') {
                        if (ch == orig) continue
                        cs[i] = ch
                        val cand = String(cs)
                        if (words.remove(cand)) {
                            if (cand == endWord) return steps + 1
                            next.add(cand)
                        }
                    }
                    cs[i] = orig
                }
            }
            level = next
            steps++
        }
        return 0
    }
}
