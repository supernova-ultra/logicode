import java.util.PriorityQueue

class Solution {
    fun lastStoneWeight(stones: IntArray): Int {
        val heap = PriorityQueue<Int>(compareByDescending { it })
        stones.forEach { heap.add(it) }
        while (heap.size > 1) {
            val y = heap.poll()
            val x = heap.poll()
            if (y > x) heap.add(y - x)
        }
        return heap.peek() ?: 0
    }
}
