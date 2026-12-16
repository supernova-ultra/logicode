class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        n = len(matrix)

        def count(x):
            r, c, total = n - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] <= x:
                    total += r + 1
                    c += 1
                else:
                    r -= 1
            return total

        lo, hi = matrix[0][0], matrix[n - 1][n - 1]
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
