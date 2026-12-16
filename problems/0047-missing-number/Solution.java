class Solution {
    public int missingNumber(int[] nums) {
        long n = nums.length;
        long sum = 0;
        for (int v : nums) sum += v;
        return (int) (n * (n + 1) / 2 - sum);
    }
}
