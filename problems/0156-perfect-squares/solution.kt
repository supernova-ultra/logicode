class Solution {
    fun numSquares(n: Int): Int {
        // BFS over remainders: level = number of squares used.
        val seen = BooleanArray(n + 1)
        var level = listOf(n)
        seen[n] = true
        var steps = 0
        while (true) {
            steps++
            val next = mutableListOf<Int>()
            for (r in level) {
                var k = 1
                while (k * k <= r) {
                    val left = r - k * k
                    if (left == 0) return steps
                    if (!seen[left]) {
                        seen[left] = true
                        next.add(left)
                    }
                    k++
                }
            }
            level = next
        }
    }
}
