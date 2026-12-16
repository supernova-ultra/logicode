class Solution {
    private final List<List<Integer>> answer = new ArrayList<>();
    private final List<Integer> path = new ArrayList<>();

    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);
        dfs(candidates, 0, target);
        return answer;
    }

    private void dfs(int[] c, int start, int left) {
        if (left == 0) {
            answer.add(new ArrayList<>(path));
            return;
        }
        for (int i = start; i < c.length && c[i] <= left; i++) {
            if (i > start && c[i] == c[i - 1]) continue;
            path.add(c[i]);
            dfs(c, i + 1, left - c[i]);
            path.remove(path.size() - 1);
        }
    }
}
