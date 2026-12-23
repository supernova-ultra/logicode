class Solution {
    fun wordPattern(pattern: String, s: String): Boolean {
        val words = s.split(" ")
        if (words.size != pattern.length) return false
        val word = HashMap<Char, String>()
        val letter = HashMap<String, Char>()
        for ((i, w) in words.withIndex()) {
            val c = pattern[i]
            if (word.getOrPut(c) { w } != w || letter.getOrPut(w) { c } != c) return false
        }
        return true
    }
}
