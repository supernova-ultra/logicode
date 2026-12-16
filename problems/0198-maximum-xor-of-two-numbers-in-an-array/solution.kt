class Solution {
    fun findMaximumXOR(nums: IntArray): Int {
        // Bit by bit with a hash set of prefixes.
        var ans = 0
        val prefixes = HashSet<Int>()
        for (b in 30 downTo 0) {
            prefixes.clear()
            for (x in nums) prefixes.add(x shr b)
            val want = (ans or (1 shl b)) shr b
            if (prefixes.any { (it xor want) in prefixes }) ans = ans or (1 shl b)
        }
        return ans
    }
}
