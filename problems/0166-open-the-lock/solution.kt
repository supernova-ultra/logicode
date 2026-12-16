class Solution {
    fun openLock(deadends: Array<String>, target: String): Int {
        // Bidirectional BFS: grow the smaller frontier each step.
        val dead = deadends.map { it.toInt() }.toHashSet()
        if (0 in dead) return -1
        val goal = target.toInt()
        if (goal == 0) return 0
        val pow = intArrayOf(1000, 100, 10, 1)
        var front = hashSetOf(0)
        var back = hashSetOf(goal)
        val seen = hashSetOf(0, goal)
        var steps = 0
        while (front.isNotEmpty() && back.isNotEmpty()) {
            if (front.size > back.size) front = back.also { back = front }
            steps++
            val next = HashSet<Int>()
            for (s in front) {
                for (p in pow) {
                    val digit = s / p % 10
                    for (nd in intArrayOf((digit + 1) % 10, (digit + 9) % 10)) {
                        val n = s + (nd - digit) * p
                        if (n in back) return steps
                        if (n !in dead && seen.add(n)) next.add(n)
                    }
                }
            }
            front = next
        }
        return -1
    }
}
