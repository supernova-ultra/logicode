class Solution {
    fun findKthLargest(nums: IntArray, k: Int): Int {
        val heap = PriorityQueue<Int>()
        for (x in nums) {
            heap.offer(x)
            if (heap.size > k) heap.poll()
        }
        return heap.peek()
    }
}
