class Solution {
    vector<string> out;
    string cur;

    void go(int n, int open, int close) {
        if ((int) cur.size() == 2 * n) {
            out.push_back(cur);
            return;
        }
        if (open < n) {
            cur.push_back('(');
            go(n, open + 1, close);
            cur.pop_back();
        }
        if (close < open) {
            cur.push_back(')');
            go(n, open, close + 1);
            cur.pop_back();
        }
    }

public:
    vector<string> generateParenthesis(int n) {
        go(n, 0, 0);
        return out;
    }
};
