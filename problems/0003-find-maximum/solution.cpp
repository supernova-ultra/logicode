class Solution {
public:
    int findMax(vector<int>& nums) {
        int best = nums[0];
        for (int x : nums) {
            if (x > best) {
                best = x;
            }
        }
        return best;
    }
};
