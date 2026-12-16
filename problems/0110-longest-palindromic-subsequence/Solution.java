class Solution {
    public int longestPalindromeSubseq(String s) {
        int n = s.length();
        int[] nxt = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int[] cur = new int[n];
            cur[i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (s.charAt(i) == s.charAt(j)) cur[j] = 2 + nxt[j - 1];
                else cur[j] = Math.max(nxt[j], cur[j - 1]);
            }
            nxt = cur;
        }
        return nxt[n - 1];
    }
}
