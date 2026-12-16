class Solution {
    public int myAtoi(String s) {
        int i = 0, n = s.length();
        while (i < n && s.charAt(i) == ' ') i++;
        int sign = 1;
        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {
            if (s.charAt(i) == '-') sign = -1;
            i++;
        }
        long limit = sign < 0 ? 2147483648L : 2147483647L;
        long num = 0;
        while (i < n && Character.isDigit(s.charAt(i))) {
            int d = s.charAt(i) - '0';
            if (num > (limit - d) / 10) return (int) (sign * limit);
            num = num * 10 + d;
            i++;
        }
        return (int) (sign * num);
    }
}
