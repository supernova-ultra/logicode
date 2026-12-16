import java.util.PriorityQueue

class Solution {
    fun leastInterval(tasks: CharArray, n: Int): Int {
        // Simulation with a max-heap: in every frame of n + 1 slots run the types with the most tasks left.
        val count = IntArray(26)
        for (t in tasks) count[t - 'A']++
        val heap = PriorityQueue<Int>(compareByDescending { it })
        count.filter { it > 0 }.forEach { heap.add(it) }
        var time = 0
        while (heap.isNotEmpty()) {
            val left = mutableListOf<Int>()
            var slots = 0
            while (slots < n + 1 && heap.isNotEmpty()) {
                val c = heap.poll() - 1
                if (c > 0) left.add(c)
                slots++
            }
            left.forEach { heap.add(it) }
            time += if (heap.isEmpty()) slots else n + 1
        }
        return time
    }
}
