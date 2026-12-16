class Solution {
    fun partition(head: ListNode?, x: Int): ListNode? {
        val lessHead = ListNode(0)
        val restHead = ListNode(0)
        var less = lessHead
        var rest = restHead
        var node = head
        while (node != null) {
            val next = node.next
            node.next = null
            if (node.`val` < x) { less.next = node; less = node } else { rest.next = node; rest = node }
            node = next
        }
        less.next = restHead.next
        return lessHead.next
    }
}
