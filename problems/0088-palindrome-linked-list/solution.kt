class Solution {
    fun isPalindrome(head: ListNode?): Boolean {
        var slow = head
        var fast = head
        while (fast?.next != null) {
            slow = slow!!.next
            fast = fast.next!!.next
        }
        var prev: ListNode? = null
        while (slow != null) {
            val next = slow.next
            slow.next = prev
            prev = slow
            slow = next
        }
        var a = head
        var b = prev
        while (b != null) {
            if (a!!.`val` != b.`val`) return false
            a = a.next
            b = b.next
        }
        return true
    }
}
