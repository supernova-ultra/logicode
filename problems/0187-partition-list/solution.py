class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        less_head = less = ListNode(0)
        rest_head = rest = ListNode(0)
        node = head
        while node:
            if node.val < x:
                less.next = node
                less = node
            else:
                rest.next = node
                rest = node
            node = node.next
        rest.next = None
        less.next = rest_head.next
        return less_head.next
