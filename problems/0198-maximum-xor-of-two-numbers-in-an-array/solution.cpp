class Solution {
public:
    int findMaximumXOR(vector<int>& nums) {
        vector<array<int, 2>> child(1, {0, 0});
        child.reserve(nums.size() * 31 + 1);
        for (int x : nums) {
            int node = 0;
            for (int b = 30; b >= 0; b--) {
                int t = (x >> b) & 1;
                if (!child[node][t]) {
                    child[node][t] = child.size();
                    child.push_back({0, 0});
                }
                node = child[node][t];
            }
        }
        int best = 0;
        for (int x : nums) {
            int node = 0, cur = 0;
            for (int b = 30; b >= 0; b--) {
                int t = (x >> b) & 1;
                if (child[node][1 - t]) {
                    cur |= 1 << b;
                    node = child[node][1 - t];
                } else {
                    node = child[node][t];
                }
            }
            best = max(best, cur);
        }
        return best;
    }
};
