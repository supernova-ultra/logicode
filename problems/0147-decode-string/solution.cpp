class Solution {
public:
    string decodeString(string s) {
        vector<pair<string, int>> stack;
        string cur;
        int num = 0;
        for (char ch : s) {
            if (isdigit((unsigned char) ch)) {
                num = num * 10 + (ch - '0');
            } else if (ch == '[') {
                stack.push_back({cur, num});
                cur.clear();
                num = 0;
            } else if (ch == ']') {
                auto [prev, k] = stack.back();
                stack.pop_back();
                string rep;
                rep.reserve(cur.size() * k);
                for (int j = 0; j < k; j++) rep += cur;
                cur = prev + rep;
            } else {
                cur += ch;
            }
        }
        return cur;
    }
};
