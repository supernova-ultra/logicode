class Solution {
    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        int[] dist = new int[n * n], queue = new int[n * n];
        int head = 0, tail = 0;
        queue[tail++] = 0;
        dist[0] = 1;
        while (head < tail) {
            int cell = queue[head++], i = cell / n, j = cell % n;
            if (i == n - 1 && j == n - 1) return dist[cell];
            for (int x = i - 1; x <= i + 1; x++) {
                for (int y = j - 1; y <= j + 1; y++) {
                    if (x < 0 || y < 0 || x >= n || y >= n || grid[x][y] == 1 || dist[x * n + y] != 0) continue;
                    dist[x * n + y] = dist[cell] + 1;
                    queue[tail++] = x * n + y;
                }
            }
        }
        return -1;
    }
}
