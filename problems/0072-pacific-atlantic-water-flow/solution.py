from collections import deque


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])

        def climb(starts):
            seen = [[False] * n for _ in range(m)]
            q = deque()
            for r, c in starts:
                if not seen[r][c]:
                    seen[r][c] = True
                    q.append((r, c))
            while q:
                r, c = q.popleft()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n and not seen[nr][nc] and heights[nr][nc] >= heights[r][c]:
                        seen[nr][nc] = True
                        q.append((nr, nc))
            return seen

        pac = climb([(0, c) for c in range(n)] + [(r, 0) for r in range(m)])
        atl = climb([(m - 1, c) for c in range(n)] + [(r, n - 1) for r in range(m)])
        return [[r, c] for r in range(m) for c in range(n) if pac[r][c] and atl[r][c]]
