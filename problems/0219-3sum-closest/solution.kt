class Solution {
    fun threeSumClosest(nums: IntArray, target: Int): Int {
        nums.sort()
        var best = nums[0] + nums[1] + nums[2]
        for (i in 0 until nums.size - 2) {
            var l = i + 1
            var r = nums.size - 1
            while (l < r) {
                val s = nums[i] + nums[l] + nums[r]
                if (s == target) return s
                val d = Math.abs(s - target)
                val bd = Math.abs(best - target)
                if (d < bd || (d == bd && s < best)) best = s
                if (s < target) l++ else r--
            }
        }
        return best
    }
}
