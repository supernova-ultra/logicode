class Solution {
    fun reverse(x: Int): Int {
        var n = x
        var rev = 0
        while (n != 0) {
            val d = n % 10
            n /= 10
            if (rev > Int.MAX_VALUE / 10 || (rev == Int.MAX_VALUE / 10 && d > 7)) return 0
            if (rev < Int.MIN_VALUE / 10 || (rev == Int.MIN_VALUE / 10 && d < -8)) return 0
            rev = rev * 10 + d
        }
        return rev
    }
}
