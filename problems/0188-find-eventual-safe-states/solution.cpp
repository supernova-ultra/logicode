class Solution {
public:
    vector<int> eventualSafeNodes(vector<vector<int>>& graph) {
        int n = graph.size();
        vector<vector<int>> rev(n);
        vector<int> out(n);
        for (int i = 0; i < n; i++) {
            out[i] = graph[i].size();
            for (int j : graph[i]) rev[j].push_back(i);
        }
        vector<int> queue;
        for (int i = 0; i < n; i++) if (out[i] == 0) queue.push_back(i);
        vector<bool> safe(n, false);
        for (size_t h = 0; h < queue.size(); h++) {
            int j = queue[h];
            safe[j] = true;
            for (int i : rev[j]) if (--out[i] == 0) queue.push_back(i);
        }
        vector<int> res;
        for (int i = 0; i < n; i++) if (safe[i]) res.push_back(i);
        return res;
    }
};
