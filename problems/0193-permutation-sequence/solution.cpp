class Solution {
public:
    string getPermutation(int n, long long k) {
        vector<int> nums;
        for (int i = 1; i <= n; i++) nums.push_back(i);
        vector<long long> fact(n + 1, 1);
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i;
        k--;
        string out;
        for (int i = n; i >= 1; i--) {
            int idx = k / fact[i - 1];
            k %= fact[i - 1];
            if (!out.empty()) out += ' ';
            out += to_string(nums[idx]);
            nums.erase(nums.begin() + idx);
        }
        return out;
    }
};
