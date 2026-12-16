import java.util.PriorityQueue

class Solution {
    fun maxResult(nums: IntArray, k: Int): Int {
        // Max-heap of (best, index) with lazy removal of indices that left the window.
        val n = nums.size
        val heap = PriorityQueue<LongArray>(compareByDescending { it[0] })
        heap.add(longArrayOf(nums[0].toLong(), 0L))
        var cur = nums[0].toLong()
        for (i in 1 until n) {
            while (heap.peek()[1] < i - k) heap.poll()
            cur = nums[i] + heap.peek()[0]
            heap.add(longArrayOf(cur, i.toLong()))
        }
        return cur.toInt()
    }
}
