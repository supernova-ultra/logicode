class Solution {
public:
    int longestPalindrome(string s) {
        int count[128] = {0};
        for (char c : s) count[(int)c]++;
        int length = 0;
        bool odd = false;
        for (int k : count) {
            length += k / 2 * 2;
            if (k % 2) odd = true;
        }
        return length + (odd ? 1 : 0);
    }
};
