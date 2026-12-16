class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        row = [0] * n
        for i, line in enumerate(grid):
            for j, v in enumerate(line):
                if i == 0 and j == 0:
                    row[j] = v
                elif i == 0:
                    row[j] = row[j - 1] + v
                elif j == 0:
                    row[j] += v
                else:
                    row[j] = min(row[j], row[j - 1]) + v
        return row[-1]
