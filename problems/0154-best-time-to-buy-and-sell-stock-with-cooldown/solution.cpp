class Solution {
public:
    int maxProfit(vector<int>& prices) {
        const int NEG = INT_MIN / 2;
        int hold = NEG, sold = NEG, rest = 0;
        for (int p : prices) {
            int h = max(hold, rest - p), s = hold + p, r = max(rest, sold);
            hold = h;
            sold = s;
            rest = r;
        }
        return max(sold, rest);
    }
};
