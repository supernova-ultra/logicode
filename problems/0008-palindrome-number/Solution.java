class Solution {
    public boolean isPalindrome(int x) {
        if (x < 0) return false;
        long rev = 0;
        int t = x;
        while (t > 0) {
            rev = rev * 10 + t % 10;
            t /= 10;
        }
        return rev == x;
    }
}
