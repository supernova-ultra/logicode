class Solution {
    fun getPermutation(n: Int, k: Long): String {
        // Factorial number system: the digits of k − 1 in mixed radix pick the numbers.
        val digits = IntArray(n)
        var rest = k - 1
        for (radix in 1..n) {
            digits[n - radix] = (rest % radix).toInt()
            rest /= radix
        }
        val used = BooleanArray(n + 1)
        val out = ArrayList<Int>()
        for (d in digits) {
            var skip = d
            var v = 1
            while (true) {
                if (!used[v]) {
                    if (skip == 0) break
                    skip--
                }
                v++
            }
            used[v] = true
            out.add(v)
        }
        return out.joinToString(" ")
    }
}
