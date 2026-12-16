class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        start, length = 0, 1
        for c in range(2 * n - 1):
            l, r = c // 2, (c + 1) // 2        # even c: one letter, odd c: a gap
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            if r - l - 1 > length:             # strictly longer only: keeps the leftmost
                start, length = l + 1, r - l - 1
        return s[start:start + length]
