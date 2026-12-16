class Solution {
    public int characterReplacement(String s, int k) {
        int[] count = new int[26];
        int l = 0, top = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            int c = s.charAt(r) - 'A';
            top = Math.max(top, ++count[c]);
            if (r - l + 1 - top > k) count[s.charAt(l++) - 'A']--;
            best = Math.max(best, r - l + 1);
        }
        return best;
    }
}
