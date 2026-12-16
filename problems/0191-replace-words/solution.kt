class Solution {
    fun replaceWords(dictionary: Array<String>, sentence: String): String {
        // A hash set of roots; try prefixes from the shortest, up to the longest root length.
        val roots = dictionary.toHashSet()
        val maxLen = dictionary.maxOf { it.length }
        return sentence.split(' ').joinToString(" ") { word ->
            var res = word
            for (len in 1..minOf(maxLen, word.length)) {
                if (word.substring(0, len) in roots) { res = word.substring(0, len); break }
            }
            res
        }
    }
}
