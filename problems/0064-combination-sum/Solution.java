class Solution {
    private final List<List<Integer>> out = new ArrayList<>();
    private final List<Integer> path = new ArrayList<>();
    private int[] c;

    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        c = candidates.clone();
        Arrays.sort(c);
        dfs(0, target);
        return out;
    }

    private void dfs(int start, int remaining) {
        if (remaining == 0) {
            out.add(new ArrayList<>(path));
            return;
        }
        for (int i = start; i < c.length && c[i] <= remaining; i++) {
            path.add(c[i]);
            dfs(i, remaining - c[i]);
            path.remove(path.size() - 1);
        }
    }
}
