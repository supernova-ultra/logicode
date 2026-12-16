class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        limit = 2**31 if sign < 0 else 2**31 - 1
        rev = 0
        while x:
            d = x % 10
            x //= 10
            if rev > (limit - d) // 10:          # rev * 10 + d would pass the limit
                return 0
            rev = rev * 10 + d
        return sign * rev
