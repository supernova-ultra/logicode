class Solution {
    public int longestIncreasingPath(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        Integer[] order = new Integer[m * n];
        for (int k = 0; k < m * n; k++) order[k] = k;
        Arrays.sort(order, (a, b) -> Integer.compare(matrix[b / n][b % n], matrix[a / n][a % n]));
        int[] best = new int[m * n];
        int[] dx = {1, -1, 0, 0}, dy = {0, 0, 1, -1};
        int answer = 1;
        for (int cell : order) {
            int i = cell / n, j = cell % n, b = 1;
            for (int d = 0; d < 4; d++) {
                int x = i + dx[d], y = j + dy[d];
                if (x >= 0 && y >= 0 && x < m && y < n && matrix[x][y] > matrix[i][j]) b = Math.max(b, best[x * n + y] + 1);
            }
            best[cell] = b;
            answer = Math.max(answer, b);
        }
        return answer;
    }
}
