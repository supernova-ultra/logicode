class Solution {
    public int[] minInterval(int[][] intervals, int[] queries) {
        int n = intervals.length, q = queries.length;
        int[][] iv = intervals.clone();
        Arrays.sort(iv, (a, b) -> Integer.compare(a[0], b[0]));
        Integer[] order = new Integer[q];
        for (int j = 0; j < q; j++) order[j] = j;
        Arrays.sort(order, (a, b) -> Integer.compare(queries[a], queries[b]));
        int[] ans = new int[q];
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));
        int i = 0;
        for (int j : order) {
            int x = queries[j];
            while (i < n && iv[i][0] <= x) {
                heap.add(new int[]{iv[i][1] - iv[i][0] + 1, iv[i][1]});
                i++;
            }
            while (!heap.isEmpty() && heap.peek()[1] < x) heap.poll();
            ans[j] = heap.isEmpty() ? -1 : heap.peek()[0];
        }
        return ans;
    }
}
