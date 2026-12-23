class Solution:
    def gameOfLife(self, board: List[List[int]]) -> List[List[int]]:
        m, n = len(board), len(board[0])
        result = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                k = -board[r][c]                    # the cell itself is not its neighbour
                for x in range(max(r - 1, 0), min(r + 2, m)):
                    for y in range(max(c - 1, 0), min(c + 2, n)):
                        k += board[x][y]
                if k == 3 or k == 2 and board[r][c]:
                    result[r][c] = 1
        return result
