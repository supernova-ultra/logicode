class Solution {
    public int[][] merge(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        List<int[]> out = new ArrayList<>();
        out.add(intervals[0].clone());
        for (int i = 1; i < intervals.length; i++) {
            int[] last = out.get(out.size() - 1);
            if (intervals[i][0] <= last[1]) {
                last[1] = Math.max(last[1], intervals[i][1]);
            } else {
                out.add(intervals[i].clone());
            }
        }
        return out.toArray(new int[0][]);
    }
}
