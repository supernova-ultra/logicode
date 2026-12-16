class Solution {
    fun countPrimes(n: Int): Int {
        if (n < 3) return 0
        val composite = BooleanArray(n)
        var count = 0
        for (p in 2 until n) {
            if (composite[p]) continue
            count++
            var q = p.toLong() * p
            while (q < n) {
                composite[q.toInt()] = true
                q += p
            }
        }
        return count
    }
}
