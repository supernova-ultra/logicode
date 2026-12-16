class Solution {
    vector<signed char> memo;
    int m;

    bool win(int mask, int rem) {
        if (memo[mask]) return memo[mask] == 1;
        bool res = false;
        for (int i = 0; i < m && !res; i++)
            if (!(mask >> i & 1) && (i + 1 >= rem || !win(mask | 1 << i, rem - i - 1))) res = true;
        memo[mask] = res ? 1 : 2;
        return res;
    }

public:
    bool canIWin(int maxChoosableInteger, int desiredTotal) {
        m = maxChoosableInteger;
        if (desiredTotal <= 0) return true;
        if (m * (m + 1) / 2 < desiredTotal) return false;
        memo.assign(1 << m, 0);
        return win(0, desiredTotal);
    }
};
