class Solution {
    public int minimumEffortPath(int[][] heights) {
        int R = heights.length, C = heights[0].length;
        int[] dist = new int[R * C];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[0] = 0;
        PriorityQueue<long[]> heap = new PriorityQueue<>((a, b) -> Long.compare(a[0], b[0]));
        heap.add(new long[]{0, 0});
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (!heap.isEmpty()) {
            long[] top = heap.poll();
            int d = (int) top[0], u = (int) top[1];
            if (d > dist[u]) continue;
            if (u == R * C - 1) return d;
            int r = u / C, c = u % C;
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr < 0 || nr >= R || nc < 0 || nc >= C) continue;
                int nd = Math.max(d, Math.abs(heights[nr][nc] - heights[r][c]));
                int v = nr * C + nc;
                if (nd < dist[v]) {
                    dist[v] = nd;
                    heap.add(new long[]{nd, v});
                }
            }
        }
        return 0;
    }
}
