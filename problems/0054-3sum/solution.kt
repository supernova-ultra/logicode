class Solution {
    fun threeSum(nums: IntArray): List<List<Int>> {
        nums.sort()
        val n = nums.size
        val out = mutableListOf<List<Int>>()
        for (i in 0 until n - 2) {
            if (nums[i] > 0) break
            if (i > 0 && nums[i] == nums[i - 1]) continue
            var l = i + 1
            var r = n - 1
            while (l < r) {
                val s = nums[i] + nums[l] + nums[r]
                when {
                    s < 0 -> l++
                    s > 0 -> r--
                    else -> {
                        out.add(listOf(nums[i], nums[l], nums[r]))
                        l++
                        r--
                        while (l < r && nums[l] == nums[l - 1]) l++
                    }
                }
            }
        }
        return out
    }
}
