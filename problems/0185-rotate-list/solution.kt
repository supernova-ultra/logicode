class Solution {
    fun rotateRight(head: ListNode?, k: Int): ListNode? {
        // Two pointers: the lead runs k mod n steps ahead, then both walk to the end.
        if (head == null) return null
        var n = 0
        var p = head
        while (p != null) { n++; p = p.next }
        val shift = k % n
        if (shift == 0) return head
        var lead: ListNode = head
        repeat(shift) { lead = lead.next!! }
        var trail: ListNode = head
        while (lead.next != null) {
            lead = lead.next!!
            trail = trail.next!!
        }
        val newHead = trail.next
        trail.next = null
        lead.next = head
        return newHead
    }
}
