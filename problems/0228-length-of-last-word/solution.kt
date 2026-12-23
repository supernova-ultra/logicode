class Solution {
    fun lengthOfLastWord(s: String): Int = s.trimEnd().substringAfterLast(' ').length
}
