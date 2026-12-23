class Solution {
    public int findCircleNum(int[][] isConnected) {
        boolean[] seen = new boolean[isConnected.length];
        int provinces = 0;
        for (int i = 0; i < isConnected.length; i++) {
            if (!seen[i]) {
                provinces++;
                visit(isConnected, i, seen);
            }
        }
        return provinces;
    }

    private void visit(int[][] g, int city, boolean[] seen) {
        seen[city] = true;
        for (int other = 0; other < g.length; other++) {
            if (g[city][other] == 1 && !seen[other]) visit(g, other, seen);
        }
    }
}
