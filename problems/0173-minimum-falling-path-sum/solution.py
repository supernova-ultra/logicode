class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        n = len(matrix)
        prev = matrix[0][:]
        for r in range(1, n):
            row = matrix[r]
            cur = [0] * n
            for c in range(n):
                best = prev[c]
                if c > 0 and prev[c - 1] < best:
                    best = prev[c - 1]
                if c + 1 < n and prev[c + 1] < best:
                    best = prev[c + 1]
                cur[c] = row[c] + best
            prev = cur
        return min(prev)
