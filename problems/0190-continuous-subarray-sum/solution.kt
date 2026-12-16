class Solution {
    fun checkSubarraySum(nums: IntArray, k: Int): Boolean {
        // Insert the remainder of the prefix one step late, so any match is at least 2 long.
        val seen = HashSet<Long>()
        var prev = 0L
        var cur = 0L
        for (x in nums) {
            cur = (cur + x) % k
            if (cur in seen) return true
            seen.add(prev)
            prev = cur
        }
        return false
    }
}
