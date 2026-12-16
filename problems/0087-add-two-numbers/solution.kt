class Solution {
    fun addTwoNumbers(l1: ListNode?, l2: ListNode?): ListNode? {
        val dummy = ListNode(0)
        var tail = dummy
        var a = l1
        var b = l2
        var carry = 0
        while (a != null || b != null || carry != 0) {
            var s = carry
            if (a != null) {
                s += a.`val`
                a = a.next
            }
            if (b != null) {
                s += b.`val`
                b = b.next
            }
            val node = ListNode(s % 10)
            tail.next = node
            tail = node
            carry = s / 10
        }
        return dummy.next
    }
}
