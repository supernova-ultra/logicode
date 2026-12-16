class Solution {
    int need[26] = {0}, have[26] = {0}, matched = 0;

    void change(int k, int d) {
        if (have[k] == need[k]) matched--;
        have[k] += d;
        if (have[k] == need[k]) matched++;
    }

public:
    vector<int> findAnagrams(string s, string p) {
        int m = p.size();
        vector<int> out;
        for (char c : p) need[c - 'a']++;
        for (int k = 0; k < 26; k++) if (need[k] == 0) matched++;
        for (int r = 0; r < (int) s.size(); r++) {
            change(s[r] - 'a', 1);
            if (r >= m) change(s[r - m] - 'a', -1);
            if (matched == 26) out.push_back(r - m + 1);
        }
        return out;
    }
};
