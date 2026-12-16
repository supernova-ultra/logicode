class Solution {
    fun numIslands(grid: Array<CharArray>): Int {
        var count = 0
        for (i in grid.indices) {
            for (j in grid[0].indices) {
                if (grid[i][j] == '1') {
                    count++
                    sink(grid, i, j)
                }
            }
        }
        return count
    }

    private fun sink(grid: Array<CharArray>, i: Int, j: Int) {
        if (i < 0 || i >= grid.size || j < 0 || j >= grid[0].size || grid[i][j] != '1') return
        grid[i][j] = '0'
        sink(grid, i + 1, j)
        sink(grid, i - 1, j)
        sink(grid, i, j + 1)
        sink(grid, i, j - 1)
    }
}
