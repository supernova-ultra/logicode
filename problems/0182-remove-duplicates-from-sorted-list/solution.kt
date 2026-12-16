class Solution {
    fun deleteDuplicates(head: ListNode?): ListNode? {
        // Walk with a "last kept" pointer and link only nodes with a new value.
        if (head == null) return null
        var last: ListNode = head
        var node = head.next
        while (node != null) {
            if (node.`val` != last.`val`) {
                last.next = node
                last = node
            }
            node = node.next
        }
        last.next = null
        return head
    }
}
