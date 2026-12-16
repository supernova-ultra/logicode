class Solution {
    public int[] eventualSafeNodes(int[][] graph) {
        int n = graph.length;
        List<List<Integer>> rev = new ArrayList<>();
        for (int i = 0; i < n; i++) rev.add(new ArrayList<>());
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            out[i] = graph[i].length;
            for (int j : graph[i]) rev.get(j).add(i);
        }
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (out[i] == 0) queue.add(i);
        boolean[] safe = new boolean[n];
        while (!queue.isEmpty()) {
            int j = queue.poll();
            safe[j] = true;
            for (int i : rev.get(j)) if (--out[i] == 0) queue.add(i);
        }
        int count = 0;
        for (boolean s : safe) if (s) count++;
        int[] res = new int[count];
        for (int i = 0, k = 0; i < n; i++) if (safe[i]) res[k++] = i;
        return res;
    }
}
