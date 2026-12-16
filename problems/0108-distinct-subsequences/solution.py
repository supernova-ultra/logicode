class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n = len(t)
        ways = [1] + [0] * n
        for c in s:
            for j in range(n, 0, -1):            # large to small: ways[j − 1] is still the old row
                if t[j - 1] == c:
                    ways[j] += ways[j - 1]
        return ways[n]
