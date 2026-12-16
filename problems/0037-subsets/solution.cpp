class Solution {
    vector<vector<int>> answer;
    vector<int> path;

    void dfs(vector<int>& nums, size_t i) {
        if (i == nums.size()) {
            answer.push_back(path);
            return;
        }
        path.push_back(nums[i]);
        dfs(nums, i + 1);
        path.pop_back();
        dfs(nums, i + 1);
    }

public:
    vector<vector<int>> subsets(vector<int>& nums) {
        dfs(nums, 0);
        return answer;
    }
};
