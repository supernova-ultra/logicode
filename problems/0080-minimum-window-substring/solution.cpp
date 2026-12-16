class Solution {
public:
    string minWindow(string s, string t) {
        int need[128] = {0};
        for (char ch : t) need[(int) ch]++;
        int missing = t.size(), bestLen = INT_MAX, bestL = 0, l = 0;
        for (int r = 0; r < (int) s.size(); r++) {
            int c = s[r];
            if (need[c] > 0) missing--;
            need[c]--;
            while (missing == 0) {
                if (r - l + 1 < bestLen) {
                    bestLen = r - l + 1;
                    bestL = l;
                }
                int d = s[l++];
                if (++need[d] > 0) missing++;
            }
        }
        return bestLen == INT_MAX ? "" : s.substr(bestL, bestLen);
    }
};
