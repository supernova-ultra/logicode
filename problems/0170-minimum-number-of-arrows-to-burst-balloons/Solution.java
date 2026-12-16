class Solution {
    public int findMinArrowShots(int[][] points) {
        Arrays.sort(points, (a, b) -> Integer.compare(a[1], b[1]));
        int count = 1;
        int arrow = points[0][1];
        for (int[] p : points) {
            if (p[0] > arrow) {
                count++;
                arrow = p[1];
            }
        }
        return count;
    }
}
