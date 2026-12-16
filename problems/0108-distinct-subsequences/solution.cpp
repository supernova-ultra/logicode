class Solution {
public:
    int numDistinct(string s, string t) {
        int n = t.size();
        vector<long long> ways(n + 1, 0);
        ways[0] = 1;
        for (char c : s) {
            for (int j = n; j >= 1; j--) {
                if (t[j - 1] == c) ways[j] += ways[j - 1];
            }
        }
        return (int) ways[n];
    }
};
