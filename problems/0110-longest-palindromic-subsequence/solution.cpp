class Solution {
public:
    int longestPalindromeSubseq(string s) {
        int n = s.size();
        vector<int> nxt(n, 0), cur(n, 0);
        for (int i = n - 1; i >= 0; i--) {
            fill(cur.begin(), cur.end(), 0);
            cur[i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (s[i] == s[j]) cur[j] = 2 + nxt[j - 1];
                else cur[j] = max(nxt[j], cur[j - 1]);
            }
            swap(nxt, cur);
        }
        return nxt[n - 1];
    }
};
