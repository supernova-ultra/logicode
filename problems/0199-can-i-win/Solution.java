class Solution {
    private byte[] memo;
    private int m;

    public boolean canIWin(int maxChoosableInteger, int desiredTotal) {
        m = maxChoosableInteger;
        if (desiredTotal <= 0) return true;
        if (m * (m + 1) / 2 < desiredTotal) return false;
        memo = new byte[1 << m];
        return win(0, desiredTotal);
    }

    private boolean win(int mask, int rem) {
        if (memo[mask] != 0) return memo[mask] == 1;
        boolean res = false;
        for (int i = 0; i < m && !res; i++) {
            if ((mask >> i & 1) == 0 && (i + 1 >= rem || !win(mask | 1 << i, rem - i - 1))) res = true;
        }
        memo[mask] = (byte) (res ? 1 : 2);
        return res;
    }
}
