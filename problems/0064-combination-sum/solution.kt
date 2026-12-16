class Solution {
    private val out = mutableListOf<List<Int>>()
    private val path = mutableListOf<Int>()
    private lateinit var c: IntArray

    fun combinationSum(candidates: IntArray, target: Int): List<List<Int>> {
        c = candidates.sortedArray()
        dfs(0, target)
        return out
    }

    private fun dfs(start: Int, remaining: Int) {
        if (remaining == 0) {
            out.add(path.toList())
            return
        }
        var i = start
        while (i < c.size && c[i] <= remaining) {
            path.add(c[i])
            dfs(i, remaining - c[i])
            path.removeAt(path.size - 1)
            i++
        }
    }
}
