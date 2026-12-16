/**
 * @param {ListNode} head
 * @param {number} x
 * @return {ListNode}
 */
var partition = function(head, x) {
    const lessHead = new ListNode(0), restHead = new ListNode(0);
    let less = lessHead, rest = restHead;
    for (let node = head; node; node = node.next) {
        if (node.val < x) { less.next = node; less = node; }
        else { rest.next = node; rest = node; }
    }
    rest.next = null;
    less.next = restHead.next;
    return lessHead.next;
};
