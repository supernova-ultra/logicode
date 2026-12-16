class Solution {
    public int kthSmallest(int[][] matrix, int k) {
        int n = matrix.length;
        long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            long mid = Math.floorDiv(lo + hi, 2);
            if (count(matrix, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }

    private long count(int[][] m, long x) {
        int n = m.length, r = n - 1, c = 0;
        long total = 0;
        while (r >= 0 && c < n) {
            if (m[r][c] <= x) {
                total += r + 1;
                c++;
            } else {
                r--;
            }
        }
        return total;
    }
}
