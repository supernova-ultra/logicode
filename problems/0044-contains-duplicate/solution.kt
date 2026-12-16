class Solution {
    fun containsDuplicate(nums: IntArray): Boolean {
        val seen = HashSet<Int>()
        for (v in nums) {
            if (!seen.add(v)) return true
        }
        return false
    }
}
