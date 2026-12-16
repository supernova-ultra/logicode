class Solution {
    vector<vector<int>> answer;
    vector<int> path;

    void dfs(const vector<int>& nums, int start) {
        answer.push_back(path);
        for (int i = start; i < (int) nums.size(); i++) {
            if (i > start && nums[i] == nums[i - 1]) continue;
            path.push_back(nums[i]);
            dfs(nums, i + 1);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        dfs(nums, 0);
        return answer;
    }
};
