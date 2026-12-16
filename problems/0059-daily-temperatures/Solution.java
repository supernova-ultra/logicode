class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.length;
        int[] answer = new int[n];
        int[] stack = new int[n];
        int size = 0;
        for (int i = 0; i < n; i++) {
            while (size > 0 && temperatures[stack[size - 1]] < temperatures[i]) {
                int j = stack[--size];
                answer[j] = i - j;
            }
            stack[size++] = i;
        }
        return answer;
    }
}
