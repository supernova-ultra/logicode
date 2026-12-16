class Solution {
    fun longestConsecutive(nums: IntArray): Int {
        val s = nums.toHashSet()
        var best = 0
        for (x in s) {
            if (x - 1 in s) continue
            var len = 1
            while (x + len in s) len++
            best = maxOf(best, len)
        }
        return best
    }
}
