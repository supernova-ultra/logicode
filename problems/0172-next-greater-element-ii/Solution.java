class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] ans = new int[n];
        Arrays.fill(ans, -1);
        int[] stack = new int[n];
        int top = 0;
        for (int j = 0; j < 2 * n; j++) {
            int x = nums[j % n];
            while (top > 0 && nums[stack[top - 1]] < x) ans[stack[--top]] = x;
            if (j < n) stack[top++] = j;
        }
        return ans;
    }
}
