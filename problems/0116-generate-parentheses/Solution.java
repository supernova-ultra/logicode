class Solution {
    public String[] generateParenthesis(int n) {
        List<String> out = new ArrayList<>();
        go(n, 0, 0, new StringBuilder(), out);
        return out.toArray(new String[0]);
    }

    private void go(int n, int open, int close, StringBuilder cur, List<String> out) {
        if (cur.length() == 2 * n) {
            out.add(cur.toString());
            return;
        }
        if (open < n) {
            cur.append('(');
            go(n, open + 1, close, cur, out);
            cur.deleteCharAt(cur.length() - 1);
        }
        if (close < open) {
            cur.append(')');
            go(n, open, close + 1, cur, out);
            cur.deleteCharAt(cur.length() - 1);
        }
    }
}
