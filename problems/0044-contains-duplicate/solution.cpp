class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        unordered_set<int> seen;
        seen.reserve(nums.size() * 2);
        for (int v : nums) {
            if (!seen.insert(v).second) return true;
        }
        return false;
    }
};
