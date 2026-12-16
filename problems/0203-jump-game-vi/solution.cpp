class Solution {
public:
    int maxResult(vector<int>& nums, int k) {
        int n = nums.size();
        vector<int> best(n);
        deque<int> dq;
        best[0] = nums[0];
        dq.push_back(0);
        for (int i = 1; i < n; i++) {
            if (dq.front() < i - k) dq.pop_front();
            best[i] = nums[i] + best[dq.front()];
            while (!dq.empty() && best[dq.back()] <= best[i]) dq.pop_back();
            dq.push_back(i);
        }
        return best[n - 1];
    }
};
