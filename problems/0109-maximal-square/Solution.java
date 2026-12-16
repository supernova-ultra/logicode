class Solution {
    public int maximalSquare(char[][] matrix) {
        int n = matrix[0].length, best = 0;
        int[] side = new int[n + 1];
        for (char[] row : matrix) {
            int diag = 0;
            for (int j = 0; j < n; j++) {
                int up = side[j + 1];
                if (row[j] == '1') {
                    side[j + 1] = 1 + Math.min(up, Math.min(side[j], diag));
                    best = Math.max(best, side[j + 1]);
                } else {
                    side[j + 1] = 0;
                }
                diag = up;
            }
        }
        return best * best;
    }
}
