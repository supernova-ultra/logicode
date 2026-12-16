class Solution {
    public boolean isPalindrome(String s) {
        int l = 0, r = s.length() - 1;
        while (l < r) {
            char a = s.charAt(l), b = s.charAt(r);
            if (!ok(a)) l++;
            else if (!ok(b)) r--;
            else {
                if (Character.toLowerCase(a) != Character.toLowerCase(b)) return false;
                l++;
                r--;
            }
        }
        return true;
    }

    private boolean ok(char c) {
        return (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9');
    }
}
