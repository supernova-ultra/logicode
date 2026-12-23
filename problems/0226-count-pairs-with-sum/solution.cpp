class Solution {
public:
    int countPairs(vector<int>& nums, int target) {
        unordered_map<int, int> seen;
        int pairs = 0;
        for (int x : nums) {
            auto it = seen.find(target - x);
            if (it != seen.end()) pairs += it->second;
            seen[x]++;
        }
        return pairs;
    }
};
