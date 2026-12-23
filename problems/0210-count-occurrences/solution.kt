class Solution {
    fun countOccurrences(nums: IntArray, target: Int): Int {
        var count = 0
        for (x in nums) {
            if (x == target) count++
        }
        return count
    }
}
