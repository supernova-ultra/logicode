class Solution {
    fun findTargetSumWays(nums: IntArray, target: Int): Int {
        val total = nums.sum()
        if (Math.abs(target) > total || (total + target) % 2 != 0) return 0
        val goal = (total + target) / 2
        val ways = IntArray(goal + 1)
        ways[0] = 1
        for (x in nums) {
            for (s in goal downTo x) ways[s] += ways[s - x]
        }
        return ways[goal]
    }
}
