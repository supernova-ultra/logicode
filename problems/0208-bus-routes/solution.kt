class Solution {
    fun numBusesToDestination(routes: Array<IntArray>, source: Int, target: Int): Int {
        // BFS level by level over buses; each level is one more bus taken.
        if (source == target) return 0
        val busesAt = HashMap<Int, MutableList<Int>>()
        for ((b, r) in routes.withIndex()) for (s in r) busesAt.getOrPut(s) { ArrayList() }.add(b)
        val usedBus = BooleanArray(routes.size)
        val seenStop = HashSet<Int>()
        var stops = listOf(source)
        seenStop.add(source)
        var taken = 0
        while (stops.isNotEmpty()) {
            taken++
            val next = ArrayList<Int>()
            for (s in stops) for (b in busesAt[s] ?: emptyList<Int>()) {
                if (usedBus[b]) continue
                usedBus[b] = true
                for (t in routes[b]) {
                    if (t == target) return taken
                    if (seenStop.add(t)) next.add(t)
                }
            }
            stops = next
        }
        return -1
    }
}
