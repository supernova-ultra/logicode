class Solution {
public:
    bool isIsomorphic(string s, string t) {
        int st[128] = {0}, ts[128] = {0};
        for (int i = 0; i < (int)s.size(); i++) {
            int a = s[i], b = t[i];
            if (st[a] && st[a] != b) return false;
            if (ts[b] && ts[b] != a) return false;
            st[a] = b;
            ts[b] = a;
        }
        return true;
    }
};
