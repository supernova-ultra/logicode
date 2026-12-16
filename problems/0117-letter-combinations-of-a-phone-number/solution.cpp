class Solution {
    const vector<string> keys = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    vector<string> out;
    string cur;

    void go(const string& digits, size_t i) {
        if (i == digits.size()) {
            out.push_back(cur);
            return;
        }
        for (char c : keys[digits[i] - '0']) {
            cur.push_back(c);
            go(digits, i + 1);
            cur.pop_back();
        }
    }

public:
    vector<string> letterCombinations(string digits) {
        if (digits.empty()) return {};
        go(digits, 0);
        return out;
    }
};
