class Solution {
    fun majorityElement(nums: IntArray): Int {
        var candidate = 0
        var count = 0
        for (v in nums) {
            if (count == 0) candidate = v
            count += if (v == candidate) 1 else -1
        }
        return candidate
    }
}
