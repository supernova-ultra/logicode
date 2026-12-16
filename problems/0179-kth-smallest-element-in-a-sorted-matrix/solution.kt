import java.util.PriorityQueue

class Solution {
    fun kthSmallest(matrix: Array<IntArray>, k: Int): Int {
        // A min-heap over the rows: pop k times, each time pushing the next cell of that row.
        val n = matrix.size
        val heap = PriorityQueue<IntArray>(compareBy { matrix[it[0]][it[1]] })
        for (r in 0 until minOf(n, k)) heap.add(intArrayOf(r, 0))
        var cell = heap.peek()
        repeat(k) {
            cell = heap.poll()
            if (cell[1] + 1 < n) heap.add(intArrayOf(cell[0], cell[1] + 1))
        }
        return matrix[cell[0]][cell[1]]
    }
}
