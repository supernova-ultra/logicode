class Solution {
    public int splitArray(int[] nums, int k) {
        int lo = 0, hi = 0;
        for (int x : nums) {
            lo = Math.max(lo, x);
            hi += x;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (parts(nums, mid) <= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int parts(int[] nums, int limit) {
        int count = 1, cur = 0;
        for (int x : nums) {
            if (cur + x > limit) {
                count++;
                cur = 0;
            }
            cur += x;
        }
        return count;
    }
}
