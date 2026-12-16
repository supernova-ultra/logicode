class Solution {
    fun countVowels(s: String): Int {
        var count = 0
        for (c in s) {
            if (c.lowercaseChar() in "aeiou") {
                count++
            }
        }
        return count
    }
}
