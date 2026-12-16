class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        best = triangle[-1][:]
        for i in range(len(triangle) - 2, -1, -1):
            row = triangle[i]
            for j in range(i + 1):
                best[j] = row[j] + min(best[j], best[j + 1])
        return best[0]
