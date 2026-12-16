class Solution {
public:
    long long subarraySum(vector<int>& nums, int k) {
        unordered_map<int, int> count;
        count.reserve(nums.size() * 2 + 1);
        count[0] = 1;
        int sum = 0;
        long long answer = 0;
        for (int v : nums) {
            sum += v;
            auto it = count.find(sum - k);
            if (it != count.end()) answer += it->second;
            count[sum]++;
        }
        return answer;
    }
};
