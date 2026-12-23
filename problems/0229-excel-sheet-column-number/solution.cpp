class Solution {
public:
    int titleToNumber(string columnTitle) {
        int n = 0;
        for (char c : columnTitle) {
            n = n * 26 + (c - 'A' + 1);
        }
        return n;
    }
};
