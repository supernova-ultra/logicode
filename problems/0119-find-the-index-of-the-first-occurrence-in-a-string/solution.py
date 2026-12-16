class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        m = len(needle)
        pi = [0] * m                          # prefix function of needle
        k = 0
        for j in range(1, m):
            while k and needle[j] != needle[k]:
                k = pi[k - 1]
            if needle[j] == needle[k]:
                k += 1
            pi[j] = k
        k = 0
        for i, c in enumerate(haystack):
            while k and c != needle[k]:
                k = pi[k - 1]
            if c == needle[k]:
                k += 1
            if k == m:
                return i - m + 1
        return -1
