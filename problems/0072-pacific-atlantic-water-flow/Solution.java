class Solution {
    private int m, n;
    private int[][] h;

    public List<List<Integer>> pacificAtlantic(int[][] heights) {
        h = heights;
        m = heights.length;
        n = heights[0].length;
        ArrayDeque<int[]> ps = new ArrayDeque<>(), as = new ArrayDeque<>();
        for (int c = 0; c < n; c++) {
            ps.add(new int[]{0, c});
            as.add(new int[]{m - 1, c});
        }
        for (int r = 0; r < m; r++) {
            ps.add(new int[]{r, 0});
            as.add(new int[]{r, n - 1});
        }
        boolean[][] pac = climb(ps), atl = climb(as);
        List<List<Integer>> out = new ArrayList<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (pac[r][c] && atl[r][c]) out.add(Arrays.asList(r, c));
            }
        }
        return out;
    }

    private boolean[][] climb(ArrayDeque<int[]> q) {
        boolean[][] seen = new boolean[m][n];
        for (int[] p : q) seen[p[0]][p[1]] = true;
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (!q.isEmpty()) {
            int[] p = q.poll();
            for (int k = 0; k < 4; k++) {
                int nr = p[0] + dr[k], nc = p[1] + dc[k];
                if (nr >= 0 && nc >= 0 && nr < m && nc < n && !seen[nr][nc] && h[nr][nc] >= h[p[0]][p[1]]) {
                    seen[nr][nc] = true;
                    q.add(new int[]{nr, nc});
                }
            }
        }
        return seen;
    }
}
