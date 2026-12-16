class Solution {
    public int longestPalindrome(String s) {
        int[] count = new int[128];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i)]++;
        int length = 0;
        boolean odd = false;
        for (int k : count) {
            length += k / 2 * 2;
            if (k % 2 == 1) odd = true;
        }
        return length + (odd ? 1 : 0);
    }
}
