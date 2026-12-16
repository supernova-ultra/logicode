class Solution {
    public int minimumSemesters(int n, int[][] relations) {
        List<List<Integer>> out = new ArrayList<>();
        for (int i = 0; i <= n; i++) out.add(new ArrayList<>());
        int[] indeg = new int[n + 1];
        for (int[] r : relations) {
            out.get(r[0]).add(r[1]);
            indeg[r[1]]++;
        }
        List<Integer> layer = new ArrayList<>();
        for (int v = 1; v <= n; v++) if (indeg[v] == 0) layer.add(v);
        int taken = 0, semesters = 0;
        while (!layer.isEmpty()) {
            semesters++;
            taken += layer.size();
            List<Integer> next = new ArrayList<>();
            for (int u : layer)
                for (int v : out.get(u))
                    if (--indeg[v] == 0) next.add(v);
            layer = next;
        }
        return taken == n ? semesters : -1;
    }
}
