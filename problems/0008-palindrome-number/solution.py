class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        rev, t = 0, x
        while t > 0:
            rev = rev * 10 + t % 10
            t //= 10
        return rev == x
