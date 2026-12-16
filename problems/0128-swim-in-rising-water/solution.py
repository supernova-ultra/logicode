import heapq


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        seen = [[False] * n for _ in range(n)]
        heap = [(grid[0][0], 0, 0)]
        seen[0][0] = True
        best = 0
        while heap:
            h, i, j = heapq.heappop(heap)
            best = max(best, h)
            if i == n - 1 and j == n - 1:
                return best
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < n and 0 <= y < n and not seen[x][y]:
                    seen[x][y] = True
                    heapq.heappush(heap, (grid[x][y], x, y))
        return best
