class Solution {
    fun isHappy(n: Int): Boolean {
        var slow = n
        var fast = step(n)
        while (fast != 1 && slow != fast) {
            slow = step(slow)
            fast = step(step(fast))
        }
        return fast == 1
    }

    private fun step(v: Int): Int {
        var x = v
        var s = 0
        while (x > 0) {
            val d = x % 10
            s += d * d
            x /= 10
        }
        return s
    }
}
