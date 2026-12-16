class Solution {
    fun mergeKLists(lists: Array<ListNode?>): ListNode? {
        val heap = PriorityQueue<ListNode>(compareBy { it.`val` })
        for (head in lists) {
            if (head != null) heap.offer(head)
        }
        val dummy = ListNode(0)
        var tail = dummy
        while (heap.isNotEmpty()) {
            val node = heap.poll()
            tail.next = node
            tail = node
            node.next?.let { heap.offer(it) }
        }
        return dummy.next
    }
}
