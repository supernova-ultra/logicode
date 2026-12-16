class Solution {
public:
    ListNode* mergeKLists(vector<ListNode*>& lists) {
        auto greaterVal = [](ListNode* a, ListNode* b) { return a->val > b->val; };
        priority_queue<ListNode*, vector<ListNode*>, decltype(greaterVal)> heap(greaterVal);
        for (ListNode* head : lists) {
            if (head) heap.push(head);
        }
        ListNode dummy;
        ListNode* tail = &dummy;
        while (!heap.empty()) {
            ListNode* node = heap.top();
            heap.pop();
            tail->next = node;
            tail = node;
            if (node->next) heap.push(node->next);
        }
        return dummy.next;
    }
};
