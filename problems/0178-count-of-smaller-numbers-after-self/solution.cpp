class Solution {
public:
    vector<int> countSmaller(vector<int>& nums) {
        const int OFFSET = 10001, M = 20001;
        vector<int> tree(M + 1, 0), res(nums.size());
        for (int i = (int)nums.size() - 1; i >= 0; i--) {
            int s = 0;
            for (int j = nums[i] + OFFSET - 1; j > 0; j -= j & -j) s += tree[j];
            res[i] = s;
            for (int j = nums[i] + OFFSET; j <= M; j += j & -j) tree[j]++;
        }
        return res;
    }
};
