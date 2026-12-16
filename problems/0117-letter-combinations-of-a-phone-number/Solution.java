class Solution {
    private static final String[] KEYS = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    public String[] letterCombinations(String digits) {
        List<String> out = new ArrayList<>();
        if (digits.isEmpty()) return new String[0];
        go(digits, 0, new StringBuilder(), out);
        return out.toArray(new String[0]);
    }

    private void go(String digits, int i, StringBuilder cur, List<String> out) {
        if (i == digits.length()) {
            out.add(cur.toString());
            return;
        }
        for (char c : KEYS[digits.charAt(i) - '0'].toCharArray()) {
            cur.append(c);
            go(digits, i + 1, cur, out);
            cur.deleteCharAt(cur.length() - 1);
        }
    }
}
