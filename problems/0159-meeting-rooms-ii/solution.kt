import java.util.PriorityQueue

class Solution {
    fun minMeetingRooms(intervals: Array<IntArray>): Int {
        // Min-heap of end times of the rooms in use.
        val sorted = intervals.sortedBy { it[0] }
        val heap = PriorityQueue<Int>()
        var best = 0
        for ((s, e) in sorted) {
            if (heap.isNotEmpty() && heap.peek() <= s) heap.poll()
            heap.add(e)
            best = maxOf(best, heap.size)
        }
        return best
    }
}
