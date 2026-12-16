class Solution {
    vector<vector<int>> out;
    vector<int> path, c;

    void dfs(size_t start, int remaining) {
        if (remaining == 0) {
            out.push_back(path);
            return;
        }
        for (size_t i = start; i < c.size() && c[i] <= remaining; i++) {
            path.push_back(c[i]);
            dfs(i, remaining - c[i]);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        c = candidates;
        sort(c.begin(), c.end());
        dfs(0, target);
        return out;
    }
};
