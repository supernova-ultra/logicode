class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> count = new HashMap<>();
        for (int v : nums) count.merge(v, 1, Integer::sum);
        List<List<Integer>> bucket = new ArrayList<>();
        for (int i = 0; i <= nums.length; i++) bucket.add(new ArrayList<>());
        for (Map.Entry<Integer, Integer> e : count.entrySet()) bucket.get(e.getValue()).add(e.getKey());
        int[] out = new int[k];
        int size = 0;
        for (int f = nums.length; f > 0 && size < k; f--) {
            for (int v : bucket.get(f)) {
                out[size++] = v;
                if (size == k) break;
            }
        }
        return out;
    }
}
