class Solution {
public:
    int change(int amount, vector<int>& coins) {
        vector<long long> ways(amount + 1, 0);
        ways[0] = 1;
        for (int c : coins) {
            for (int s = c; s <= amount; s++) ways[s] += ways[s - c];
        }
        return (int) ways[amount];
    }
};
