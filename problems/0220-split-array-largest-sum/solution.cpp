class Solution {
public:
    int splitArray(vector<int>& nums, int k) {
        int lo = *max_element(nums.begin(), nums.end());
        int hi = accumulate(nums.begin(), nums.end(), 0);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int count = 1, cur = 0;
            for (int x : nums) {
                if (cur + x > mid) {
                    count++;
                    cur = 0;
                }
                cur += x;
            }
            if (count <= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
