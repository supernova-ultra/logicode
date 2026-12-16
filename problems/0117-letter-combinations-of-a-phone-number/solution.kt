class Solution {
    private val keys = arrayOf("", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")

    fun letterCombinations(digits: String): Array<String> {
        if (digits.isEmpty()) return arrayOf()
        var out = listOf("")
        for (d in digits) {
            val next = ArrayList<String>()
            for (s in out) for (c in keys[d - '0']) next.add(s + c)
            out = next
        }
        return out.toTypedArray()
    }
}
