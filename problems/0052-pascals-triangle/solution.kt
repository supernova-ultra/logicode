class Solution {
    fun generate(numRows: Int): List<List<Int>> {
        val rows = mutableListOf<List<Int>>()
        for (i in 0 until numRows) {
            val row = MutableList(i + 1) { 1 }
            for (j in 1 until i) row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
            rows.add(row)
        }
        return rows
    }
}
