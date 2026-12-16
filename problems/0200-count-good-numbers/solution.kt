class Solution {
    fun countGoodNumbers(n: Long): Int {
        // 5 and 4 alternate, so use 20^(n/2) and one extra 5 when n is odd.
        val mod = 1_000_000_007L
        fun power(base: Long, exp: Long): Long {
            if (exp == 0L) return 1L
            val half = power(base, exp / 2)
            val sq = half * half % mod
            return if (exp % 2 == 1L) sq * base % mod else sq
        }
        var ans = power(20, n / 2)
        if (n % 2 == 1L) ans = ans * 5 % mod
        return ans.toInt()
    }
}
