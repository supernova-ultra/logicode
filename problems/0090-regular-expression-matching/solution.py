class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        n, m = len(s), len(p)
        # Row i = n: s is empty, so p[j..] matches only if it is a chain of "x*".
        nxt = [False] * (m + 1)
        nxt[m] = True
        for j in range(m - 1, -1, -1):
            nxt[j] = j + 1 < m and p[j + 1] == '*' and nxt[j + 2]
        for i in range(n - 1, -1, -1):
            cur = [False] * (m + 1)
            c = s[i]
            for j in range(m - 1, -1, -1):
                first = p[j] == c or p[j] == '.'
                if j + 1 < m and p[j + 1] == '*':
                    cur[j] = cur[j + 2] or (first and nxt[j])
                else:
                    cur[j] = first and nxt[j + 1]
            nxt = cur
        return nxt[0]
