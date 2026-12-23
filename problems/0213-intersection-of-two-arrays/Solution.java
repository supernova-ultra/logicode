class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        Set<Integer> seen = new HashSet<>();
        for (int x : nums1) seen.add(x);
        int[] buf = new int[nums2.length];
        int k = 0;
        for (int x : nums2) {
            if (seen.remove(x)) buf[k++] = x;   // true only the first time
        }
        return Arrays.copyOf(buf, k);
    }
}
