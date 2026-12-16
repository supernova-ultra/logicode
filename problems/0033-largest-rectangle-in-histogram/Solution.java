class Solution {
    public int largestRectangleArea(int[] heights) {
        int n = heights.length, best = 0;
        int[] stack = new int[n + 1];
        int size = 0;
        for (int i = 0; i <= n; i++) {
            int h = i < n ? heights[i] : 0;
            while (size > 0 && heights[stack[size - 1]] > h) {
                int top = stack[--size];
                int width = size == 0 ? i : i - stack[size - 1] - 1;
                best = Math.max(best, heights[top] * width);
            }
            stack[size++] = i;
        }
        return best;
    }
}
