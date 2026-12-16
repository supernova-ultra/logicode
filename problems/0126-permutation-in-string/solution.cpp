class Solution {
    int need[26] = {0}, have[26] = {0}, matched = 0;

    void change(int k, int d) {
        if (have[k] == need[k]) matched--;
        have[k] += d;
        if (have[k] == need[k]) matched++;
    }

public:
    bool checkInclusion(string s1, string s2) {
        int m = s1.size();
        for (char c : s1) need[c - 'a']++;
        for (int k = 0; k < 26; k++) if (need[k] == 0) matched++;
        for (int r = 0; r < (int) s2.size(); r++) {
            change(s2[r] - 'a', 1);
            if (r >= m) change(s2[r - m] - 'a', -1);
            if (matched == 26) return true;
        }
        return false;
    }
};
