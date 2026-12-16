class Solution {
    fun combinationSum2(candidates: IntArray, target: Int): List<List<Int>> {
        // By distinct value: take 0..count copies of each, with pruning on the remaining sum.
        val groups = candidates.toList().groupingBy { it }.eachCount().toSortedMap().toList()
        val answer = mutableListOf<List<Int>>()
        val path = mutableListOf<Int>()
        fun dfs(g: Int, left: Int) {
            if (left == 0) {
                answer.add(path.toList())
                return
            }
            if (g == groups.size || groups[g].first > left) return
            val (x, c) = groups[g]
            dfs(g + 1, left)
            var took = 0
            while (took < c && (took + 1) * x <= left) {
                path.add(x)
                took++
                dfs(g + 1, left - took * x)
            }
            repeat(took) { path.removeAt(path.size - 1) }
        }
        dfs(0, target)
        return answer
    }
}
