class Solution {
    private int[] need = new int[26], have = new int[26];
    private int matched;

    public boolean checkInclusion(String s1, String s2) {
        int m = s1.length();
        for (int i = 0; i < m; i++) need[s1.charAt(i) - 'a']++;
        for (int k = 0; k < 26; k++) if (need[k] == 0) matched++;
        for (int r = 0; r < s2.length(); r++) {
            change(s2.charAt(r) - 'a', 1);
            if (r >= m) change(s2.charAt(r - m) - 'a', -1);
            if (matched == 26) return true;
        }
        return false;
    }

    private void change(int k, int d) {
        if (have[k] == need[k]) matched--;
        have[k] += d;
        if (have[k] == need[k]) matched++;
    }
}
