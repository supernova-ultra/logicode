class Solution {
    public boolean canFinish(int numCourses, int[][] prerequisites) {
        List<List<Integer>> next = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) next.add(new ArrayList<>());
        int[] indeg = new int[numCourses];
        for (int[] p : prerequisites) {
            next.get(p[1]).add(p[0]);
            indeg[p[0]]++;
        }
        ArrayDeque<Integer> q = new ArrayDeque<>();
        for (int c = 0; c < numCourses; c++) if (indeg[c] == 0) q.add(c);
        int done = 0;
        while (!q.isEmpty()) {
            int c = q.poll();
            done++;
            for (int a : next.get(c)) {
                if (--indeg[a] == 0) q.add(a);
            }
        }
        return done == numCourses;
    }
}
