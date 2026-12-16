class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        nxt = [0] * n                        # row i + 1
        for i in range(n - 1, -1, -1):
            cur = [0] * n
            cur[i] = 1
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    cur[j] = 2 + nxt[j - 1]  # nxt[j − 1] is best[i + 1][j − 1] (0 when empty)
                else:
                    cur[j] = max(nxt[j], cur[j - 1])
            nxt = cur
        return nxt[n - 1]
