class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        const string& first = strs[0];
        for (size_t i = 0; i < first.size(); i++) {
            for (const string& s : strs) {
                if (i == s.size() || s[i] != first[i]) return first.substr(0, i);
            }
        }
        return first;
    }
};
