class Solution {
public:
    int countSubstrings(string s) {
        int n = s.size(), count = 0;
        for (int centre = 0; centre < 2 * n - 1; centre++) {
            int l = centre / 2, r = l + centre % 2;
            while (l >= 0 && r < n && s[l] == s[r]) {
                count++;
                l--;
                r++;
            }
        }
        return count;
    }
};
