class Solution {
    fun reverseBetween(head: ListNode?, left: Int, right: Int): ListNode? {
        // Classic three-part version: cut out the middle, reverse it, stitch it back.
        val dummy = ListNode(0)
        dummy.next = head
        var before: ListNode = dummy
        repeat(left - 1) { before = before.next!! }
        val first = before.next!!
        var prev: ListNode? = null
        var cur: ListNode? = first
        repeat(right - left + 1) {
            val nxt = cur!!.next
            cur!!.next = prev
            prev = cur
            cur = nxt
        }
        before.next = prev
        first.next = cur
        return dummy.next
    }
}
