class Solution {
public:
    int numDecodings(string s) {
        int prev2 = 1, prev1 = s[0] != '0' ? 1 : 0;
        for (size_t i = 2; i <= s.size(); i++) {
            int cur = s[i - 1] != '0' ? prev1 : 0;
            int two = (s[i - 2] - '0') * 10 + (s[i - 1] - '0');
            if (two >= 10 && two <= 26) cur += prev2;
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
};
