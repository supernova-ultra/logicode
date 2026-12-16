class Solution {
    private val answer = mutableListOf<List<Int>>()
    private val path = mutableListOf<Int>()

    fun subsets(nums: IntArray): List<List<Int>> {
        dfs(nums, 0)
        return answer
    }

    private fun dfs(nums: IntArray, i: Int) {
        if (i == nums.size) {
            answer.add(path.toList())
            return
        }
        path.add(nums[i])
        dfs(nums, i + 1)
        path.removeAt(path.size - 1)
        dfs(nums, i + 1)
    }
}
