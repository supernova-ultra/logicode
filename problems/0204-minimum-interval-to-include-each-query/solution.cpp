class Solution {
public:
    vector<int> minInterval(vector<vector<int>>& intervals, vector<int>& queries) {
        int n = intervals.size(), q = queries.size();
        vector<vector<int>> iv = intervals;
        sort(iv.begin(), iv.end());
        vector<int> order(q);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return queries[a] < queries[b]; });
        vector<int> ans(q, -1);
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> heap;
        int i = 0;
        for (int j : order) {
            int x = queries[j];
            while (i < n && iv[i][0] <= x) {
                heap.push({iv[i][1] - iv[i][0] + 1, iv[i][1]});
                i++;
            }
            while (!heap.empty() && heap.top().second < x) heap.pop();
            if (!heap.empty()) ans[j] = heap.top().first;
        }
        return ans;
    }
};
