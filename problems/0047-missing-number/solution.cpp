class Solution {
public:
    int missingNumber(vector<int>& nums) {
        long long n = nums.size();
        long long sum = 0;
        for (int v : nums) sum += v;
        return (int) (n * (n + 1) / 2 - sum);
    }
};
