class Solution {
public:
    int lengthOfLIS(vector<int>& nums, int k) {
        int maxV = *max_element(nums.begin(), nums.end());
        int size = 1;
        while (size <= maxV) size *= 2;
        vector<int> tree(2 * size, 0);
        int best = 0;
        for (int x : nums) {
            int m = 0;
            for (int l = max(0, x - k) + size, r = x + size; l < r; l >>= 1, r >>= 1) {
                if (l & 1) m = max(m, tree[l++]);
                if (r & 1) m = max(m, tree[--r]);
            }
            int cur = m + 1;
            best = max(best, cur);
            for (int i = x + size; i > 0 && tree[i] < cur; i >>= 1) tree[i] = cur;
        }
        return best;
    }
};
