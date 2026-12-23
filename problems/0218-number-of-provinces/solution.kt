class Solution {
    fun findCircleNum(isConnected: Array<IntArray>): Int {
        val n = isConnected.size
        val seen = BooleanArray(n)

        fun visit(city: Int) {
            seen[city] = true
            for (other in 0 until n) {
                if (isConnected[city][other] == 1 && !seen[other]) visit(other)
            }
        }

        var provinces = 0
        for (i in 0 until n) {
            if (!seen[i]) {
                provinces++
                visit(i)
            }
        }
        return provinces
    }
}
