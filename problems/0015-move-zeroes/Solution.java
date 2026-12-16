class Solution {
    public void moveZeroes(int[] nums) {
        int write = 0;
        for (int read = 0; read < nums.length; read++) {
            if (nums[read] != 0) {
                int tmp = nums[read];
                nums[read] = nums[write];
                nums[write] = tmp;
                write++;
            }
        }
    }
}
