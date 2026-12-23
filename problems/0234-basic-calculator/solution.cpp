class Solution {
public:
    int calculate(string s) {
        int result = 0, sign = 1, number = 0;
        vector<pair<int, int>> stack;
        for (char c : s) {
            if (isdigit(c)) {
                number = number * 10 + (c - '0');
            } else if (c == '+' || c == '-') {
                result += sign * number;
                number = 0;
                sign = c == '+' ? 1 : -1;
            } else if (c == '(') {
                stack.push_back({result, sign});
                result = 0;
                sign = 1;
            } else if (c == ')') {
                result += sign * number;
                number = 0;
                auto [before, outer] = stack.back();
                stack.pop_back();
                result = before + outer * result;
                sign = 1;
            }
        }
        return result + sign * number;
    }
};
