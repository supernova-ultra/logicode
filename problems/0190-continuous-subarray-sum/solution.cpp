class Solution {
public:
    bool checkSubarraySum(vector<int>& nums, int k) {
        unordered_map<long long, int> first;
        first[0] = 0;
        long long r = 0;
        for (int j = 1; j <= (int)nums.size(); j++) {
            r = (r + nums[j - 1]) % k;
            auto it = first.find(r);
            if (it != first.end()) {
                if (j - it->second >= 2) return true;
            } else {
                first[r] = j;
            }
        }
        return false;
    }
};
