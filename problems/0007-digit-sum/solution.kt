class Solution {
    fun digitSum(n: Long): Int {
        var x = n
        var sum = 0
        while (x > 0) {
            sum += (x % 10).toInt()
            x /= 10
        }
        return sum
    }
}
