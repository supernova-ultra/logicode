class Solution {
    public int calculate(String s) {
        int result = 0, sign = 1, number = 0;
        Deque<int[]> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) {
                number = number * 10 + (c - '0');
            } else if (c == '+' || c == '-') {
                result += sign * number;
                number = 0;
                sign = c == '+' ? 1 : -1;
            } else if (c == '(') {
                stack.push(new int[]{result, sign});
                result = 0;
                sign = 1;
            } else if (c == ')') {
                result += sign * number;
                number = 0;
                int[] top = stack.pop();
                result = top[0] + top[1] * result;
                sign = 1;
            }
        }
        return result + sign * number;
    }
}
