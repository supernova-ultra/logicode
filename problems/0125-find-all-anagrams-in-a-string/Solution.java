class Solution {
    private int[] need = new int[26], have = new int[26];
    private int matched;

    public int[] findAnagrams(String s, String p) {
        int m = p.length();
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < m; i++) need[p.charAt(i) - 'a']++;
        for (int k = 0; k < 26; k++) if (need[k] == 0) matched++;
        for (int r = 0; r < s.length(); r++) {
            change(s.charAt(r) - 'a', 1);
            if (r >= m) change(s.charAt(r - m) - 'a', -1);
            if (matched == 26) out.add(r - m + 1);
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }

    private void change(int k, int d) {
        if (have[k] == need[k]) matched--;
        have[k] += d;
        if (have[k] == need[k]) matched++;
    }
}
