class Solution {
    static const long long MOD = 1'000'000'007LL;

    long long power(long long a, long long e) {
        long long result = 1;
        a %= MOD;
        while (e > 0) {
            if (e & 1) result = result * a % MOD;
            a = a * a % MOD;
            e >>= 1;
        }
        return result;
    }

public:
    int countGoodNumbers(long long n) {
        return power(5, (n + 1) / 2) * power(4, n / 2) % MOD;
    }
};
