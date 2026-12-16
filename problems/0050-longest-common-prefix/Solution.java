class Solution {
    public String longestCommonPrefix(String[] strs) {
        String first = strs[0];
        for (int i = 0; i < first.length(); i++) {
            for (String s : strs) {
                if (i == s.length() || s.charAt(i) != first.charAt(i)) return first.substring(0, i);
            }
        }
        return first;
    }
}
