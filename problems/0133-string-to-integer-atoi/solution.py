class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        while i < n and s[i] == " ":
            i += 1
        sign = 1
        if i < n and s[i] in "+-":
            sign = -1 if s[i] == "-" else 1
            i += 1
        limit = 2**31 if sign < 0 else 2**31 - 1
        num = 0
        while i < n and s[i].isdigit():
            d = ord(s[i]) - 48
            if num > (limit - d) // 10:
                return sign * limit
            num = num * 10 + d
            i += 1
        return sign * num
