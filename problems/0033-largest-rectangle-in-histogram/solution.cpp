class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size(), best = 0;
        vector<int> stack;
        for (int i = 0; i <= n; i++) {
            int h = i < n ? heights[i] : 0;
            while (!stack.empty() && heights[stack.back()] > h) {
                int top = stack.back();
                stack.pop_back();
                int width = stack.empty() ? i : i - stack.back() - 1;
                best = max(best, heights[top] * width);
            }
            stack.push_back(i);
        }
        return best;
    }
};
