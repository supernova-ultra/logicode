class Solution {
    fun oddEvenList(head: ListNode?): ListNode? {
        // Two dummy heads; deal nodes out alternately, then join.
        val oddDummy = ListNode(0)
        val evenDummy = ListNode(0)
        var o = oddDummy
        var e = evenDummy
        var node = head
        var pos = 1
        while (node != null) {
            if (pos % 2 == 1) { o.next = node; o = node } else { e.next = node; e = node }
            node = node.next
            pos++
        }
        e.next = null
        o.next = evenDummy.next
        return oddDummy.next
    }
}
