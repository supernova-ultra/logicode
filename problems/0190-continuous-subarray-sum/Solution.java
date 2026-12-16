class Solution {
    public boolean checkSubarraySum(int[] nums, int k) {
        HashMap<Long, Integer> first = new HashMap<>();
        first.put(0L, 0);
        long r = 0;
        for (int j = 1; j <= nums.length; j++) {
            r = (r + nums[j - 1]) % k;
            Integer i = first.get(r);
            if (i != null) {
                if (j - i >= 2) return true;
            } else {
                first.put(r, j);
            }
        }
        return false;
    }
}
