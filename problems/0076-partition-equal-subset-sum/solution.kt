class Solution {
    fun canPartition(nums: IntArray): Boolean {
        val total = nums.sum()
        if (total % 2 != 0) return false
        val target = total / 2
        val can = BooleanArray(target + 1)
        can[0] = true
        for (x in nums) {
            for (s in target downTo x) {
                if (can[s - x]) can[s] = true
            }
        }
        return can[target]
    }
}
