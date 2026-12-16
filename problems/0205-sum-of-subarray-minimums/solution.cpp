class Solution {
public:
    int sumSubarrayMins(vector<int>& arr) {
        const long long MOD = 1'000'000'007LL;
        int n = arr.size();
        vector<int> left(n), right(n, n), stack;
        for (int i = 0; i < n; i++) {
            while (!stack.empty() && arr[stack.back()] >= arr[i]) {
                right[stack.back()] = i;
                stack.pop_back();
            }
            left[i] = stack.empty() ? -1 : stack.back();
            stack.push_back(i);
        }
        long long total = 0;
        for (int i = 0; i < n; i++) total = (total + (long long) arr[i] * (i - left[i]) % MOD * (right[i] - i)) % MOD;
        return total;
    }
};
