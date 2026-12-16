class Solution {
public:
    int minimumSemesters(int n, vector<vector<int>>& relations) {
        vector<vector<int>> out(n + 1);
        vector<int> indeg(n + 1, 0);
        for (auto& r : relations) {
            out[r[0]].push_back(r[1]);
            indeg[r[1]]++;
        }
        vector<int> layer;
        for (int v = 1; v <= n; v++) if (!indeg[v]) layer.push_back(v);
        int taken = 0, semesters = 0;
        while (!layer.empty()) {
            semesters++;
            taken += layer.size();
            vector<int> next;
            for (int u : layer)
                for (int v : out[u])
                    if (--indeg[v] == 0) next.push_back(v);
            layer = move(next);
        }
        return taken == n ? semesters : -1;
    }
};
