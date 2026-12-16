class Solution {
public:
    ListNode* partition(ListNode* head, int x) {
        ListNode lessHead(0), restHead(0);
        ListNode *less = &lessHead, *rest = &restHead;
        for (ListNode* node = head; node; node = node->next) {
            if (node->val < x) { less->next = node; less = node; }
            else { rest->next = node; rest = node; }
        }
        rest->next = nullptr;
        less->next = restHead.next;
        return lessHead.next;
    }
};
