class Solution {
    fun sortList(head: ListNode?): ListNode? {
        // Bottom-up merge sort: merge runs of size 1, 2, 4, ... with O(1) extra memory.
        var n = 0
        var p = head
        while (p != null) { n++; p = p.next }
        val dummy = ListNode(0)
        dummy.next = head
        var size = 1
        while (size < n) {
            var prev = dummy
            var cur = dummy.next
            while (cur != null) {
                val left: ListNode = cur
                val right = cut(left, size)
                cur = cut(right, size)
                prev = merge(prev, left, right)
            }
            size *= 2
        }
        return dummy.next
    }

    // Detaches the first k nodes from node and returns what follows them.
    private fun cut(node: ListNode?, k: Int): ListNode? {
        var p = node
        var i = 1
        while (p != null && i < k) { p = p.next; i++ }
        if (p == null) return null
        val rest = p.next
        p.next = null
        return rest
    }

    // Merges a and b after prev; returns the last node of the merged run.
    private fun merge(prev: ListNode, a0: ListNode?, b0: ListNode?): ListNode {
        var a = a0
        var b = b0
        var tail = prev
        while (a != null && b != null) {
            if (a.`val` <= b.`val`) { tail.next = a; a = a.next } else { tail.next = b; b = b.next }
            tail = tail.next!!
        }
        tail.next = a ?: b
        while (tail.next != null) tail = tail.next!!
        return tail
    }
}
