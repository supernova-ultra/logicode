class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        result = 0
        for r, row in enumerate(grid):
            for c, land in enumerate(row):
                if land:
                    result += 4
                    if r > 0 and grid[r - 1][c]:
                        result -= 2
                    if c > 0 and row[c - 1]:
                        result -= 2
        return result
