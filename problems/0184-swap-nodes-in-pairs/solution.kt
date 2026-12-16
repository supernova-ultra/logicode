class Solution {
    fun swapPairs(head: ListNode?): ListNode? {
        val dummy = ListNode(0)
        dummy.next = head
        var prev = dummy
        while (true) {
            val a = prev.next ?: break
            val b = a.next ?: break
            a.next = b.next
            b.next = a
            prev.next = b
            prev = a
        }
        return dummy.next
    }
}
