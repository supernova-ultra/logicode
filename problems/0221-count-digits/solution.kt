class Solution {
    fun countDigits(n: Int): Int {
        var x = n
        var count = 1
        while (x >= 10) {
            x /= 10
            count++
        }
        return count
    }
}
