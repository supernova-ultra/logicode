class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int n = nums.size(), best = n + 1, l = 0;
        long long total = 0;
        for (int r = 0; r < n; r++) {
            total += nums[r];
            while (total >= target) {
                best = min(best, r - l + 1);
                total -= nums[l++];
            }
        }
        return best <= n ? best : 0;
    }
};
