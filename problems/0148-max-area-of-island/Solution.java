class Solution {
    public int maxAreaOfIsland(int[][] grid) {
        int m = grid.length, n = grid[0].length, best = 0;
        int[] dx = {1, -1, 0, 0}, dy = {0, 0, 1, -1};
        int[] stack = new int[m * n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] != 1) continue;
                grid[i][j] = 0;
                int top = 0, area = 0;
                stack[top++] = i * n + j;
                while (top > 0) {
                    int cell = stack[--top], r = cell / n, c = cell % n;
                    area++;
                    for (int d = 0; d < 4; d++) {
                        int x = r + dx[d], y = c + dy[d];
                        if (x >= 0 && y >= 0 && x < m && y < n && grid[x][y] == 1) {
                            grid[x][y] = 0;
                            stack[top++] = x * n + y;
                        }
                    }
                }
                best = Math.max(best, area);
            }
        }
        return best;
    }
}
