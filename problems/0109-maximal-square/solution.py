class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        n = len(matrix[0])
        side = [0] * (n + 1)              # side[j + 1] is column j of the previous row
        best = 0
        for row in matrix:
            diag = 0                      # up-left value
            for j in range(n):
                up = side[j + 1]
                if row[j] == "1":
                    side[j + 1] = 1 + min(up, side[j], diag)
                    best = max(best, side[j + 1])
                else:
                    side[j + 1] = 0
                diag = up
        return best * best
