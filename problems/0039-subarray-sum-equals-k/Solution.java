class Solution {
    public long subarraySum(int[] nums, int k) {
        Map<Integer, Integer> count = new HashMap<>();
        count.put(0, 1);
        int sum = 0;
        long answer = 0;
        for (int v : nums) {
            sum += v;
            answer += count.getOrDefault(sum - k, 0);
            count.merge(sum, 1, Integer::sum);
        }
        return answer;
    }
}
