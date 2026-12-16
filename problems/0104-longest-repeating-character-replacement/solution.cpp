class Solution {
public:
    int characterReplacement(string s, int k) {
        int count[26] = {0};
        int l = 0, top = 0, best = 0;
        for (int r = 0; r < (int) s.size(); r++) {
            top = max(top, ++count[s[r] - 'A']);
            if (r - l + 1 - top > k) count[s[l++] - 'A']--;
            best = max(best, r - l + 1);
        }
        return best;
    }
};
