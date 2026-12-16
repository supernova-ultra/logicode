class Solution {
    fun canFinish(numCourses: Int, prerequisites: Array<IntArray>): Boolean {
        val next = List(numCourses) { mutableListOf<Int>() }
        val indeg = IntArray(numCourses)
        for ((a, b) in prerequisites) {
            next[b].add(a)
            indeg[a]++
        }
        val q = ArrayDeque<Int>()
        for (c in 0 until numCourses) if (indeg[c] == 0) q.addLast(c)
        var done = 0
        while (q.isNotEmpty()) {
            val c = q.removeFirst()
            done++
            for (a in next[c]) {
                indeg[a]--
                if (indeg[a] == 0) q.addLast(a)
            }
        }
        return done == numCourses
    }
}
