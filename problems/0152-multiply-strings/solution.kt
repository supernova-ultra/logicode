class Solution {
    fun multiply(num1: String, num2: String): String {
        val m = num1.length
        val n = num2.length
        val res = IntArray(m + n)
        for (i in m - 1 downTo 0) {
            val a = num1[i] - '0'
            for (j in n - 1 downTo 0) {
                val p = a * (num2[j] - '0') + res[i + j + 1]
                res[i + j + 1] = p % 10
                res[i + j] += p / 10
            }
        }
        val s = res.joinToString("").trimStart('0')
        return s.ifEmpty { "0" }
    }
}
