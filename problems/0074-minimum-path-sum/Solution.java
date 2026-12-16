class Solution {
    public int minPathSum(int[][] grid) {
        int n = grid[0].length;
        int[] row = new int[n];
        for (int i = 0; i < grid.length; i++) {
            for (int j = 0; j < n; j++) {
                int v = grid[i][j];
                if (i == 0 && j == 0) row[j] = v;
                else if (i == 0) row[j] = row[j - 1] + v;
                else if (j == 0) row[j] += v;
                else row[j] = Math.min(row[j], row[j - 1]) + v;
            }
        }
        return row[n - 1];
    }
}
