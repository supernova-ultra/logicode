class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> count;
        for (int v : nums) count[v]++;
        vector<vector<int>> bucket(nums.size() + 1);
        for (auto& [v, f] : count) bucket[f].push_back(v);
        vector<int> out;
        for (int f = nums.size(); f > 0; f--) {
            for (int v : bucket[f]) {
                out.push_back(v);
                if ((int) out.size() == k) return out;
            }
        }
        return out;
    }
};
