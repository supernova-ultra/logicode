class Solution {
public:
    int myAtoi(string s) {
        size_t i = 0, n = s.size();
        while (i < n && s[i] == ' ') i++;
        long long sign = 1;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            if (s[i] == '-') sign = -1;
            i++;
        }
        long long limit = sign < 0 ? 2147483648LL : 2147483647LL, num = 0;
        while (i < n && isdigit((unsigned char) s[i])) {
            int d = s[i] - '0';
            if (num > (limit - d) / 10) return (int) (sign * limit);
            num = num * 10 + d;
            i++;
        }
        return (int) (sign * num);
    }
};
