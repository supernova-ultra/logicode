class Solution {
public:
    vector<int> nextGreaterElements(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n, -1), st;
        for (int j = 0; j < 2 * n; j++) {
            int x = nums[j % n];
            while (!st.empty() && nums[st.back()] < x) {
                ans[st.back()] = x;
                st.pop_back();
            }
            if (j < n) st.push_back(j);
        }
        return ans;
    }
};
