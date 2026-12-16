from collections import deque


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] or grid[n - 1][n - 1]:
            return -1
        dist = [[0] * n for _ in range(n)]
        dist[0][0] = 1
        queue = deque([(0, 0)])
        while queue:
            i, j = queue.popleft()
            d = dist[i][j]
            if i == n - 1 and j == n - 1:
                return d
            for x in (i - 1, i, i + 1):
                for y in (j - 1, j, j + 1):
                    if 0 <= x < n and 0 <= y < n and not grid[x][y] and not dist[x][y]:
                        dist[x][y] = d + 1
                        queue.append((x, y))
        return -1
