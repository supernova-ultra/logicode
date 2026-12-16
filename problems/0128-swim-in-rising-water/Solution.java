class Solution {
    public int swimInWater(int[][] grid) {
        int n = grid.length, best = 0;
        boolean[][] seen = new boolean[n][n];
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        pq.add(new int[]{grid[0][0], 0, 0});
        seen[0][0] = true;
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!pq.isEmpty()) {
            int[] c = pq.poll();
            best = Math.max(best, c[0]);
            if (c[1] == n - 1 && c[2] == n - 1) return best;
            for (int[] d : dirs) {
                int x = c[1] + d[0], y = c[2] + d[1];
                if (x >= 0 && y >= 0 && x < n && y < n && !seen[x][y]) {
                    seen[x][y] = true;
                    pq.add(new int[]{grid[x][y], x, y});
                }
            }
        }
        return best;
    }
}
