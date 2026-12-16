class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> s(nums.begin(), nums.end());
        int best = 0;
        for (int x : s) {
            if (x != INT_MIN && s.count(x - 1)) continue;
            int len = 1;
            while (x + (long long) len <= INT_MAX && s.count(x + len)) len++;
            best = max(best, len);
        }
        return best;
    }
};
