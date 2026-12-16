class Solution {
    private val out = mutableListOf<List<Int>>()
    private val path = mutableListOf<Int>()
    private lateinit var used: BooleanArray

    fun permute(nums: IntArray): List<List<Int>> {
        used = BooleanArray(nums.size)
        dfs(nums)
        return out
    }

    private fun dfs(nums: IntArray) {
        if (path.size == nums.size) {
            out.add(path.toList())
            return
        }
        for (i in nums.indices) {
            if (used[i]) continue
            used[i] = true
            path.add(nums[i])
            dfs(nums)
            path.removeAt(path.size - 1)
            used[i] = false
        }
    }
}
