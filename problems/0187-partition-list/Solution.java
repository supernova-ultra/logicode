class Solution {
    public ListNode partition(ListNode head, int x) {
        ListNode lessHead = new ListNode(0), restHead = new ListNode(0);
        ListNode less = lessHead, rest = restHead;
        for (ListNode node = head; node != null; node = node.next) {
            if (node.val < x) { less.next = node; less = node; }
            else { rest.next = node; rest = node; }
        }
        rest.next = null;
        less.next = restHead.next;
        return lessHead.next;
    }
}
