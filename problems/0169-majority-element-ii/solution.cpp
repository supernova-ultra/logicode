class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int c1 = 0, c2 = 1, k1 = 0, k2 = 0;
        for (int x : nums) {
            if (x == c1) k1++;
            else if (x == c2) k2++;
            else if (k1 == 0) { c1 = x; k1 = 1; }
            else if (k2 == 0) { c2 = x; k2 = 1; }
            else { k1--; k2--; }
        }
        int n1 = 0, n2 = 0, n = nums.size();
        for (int x : nums) {
            if (x == c1) n1++;
            else if (x == c2) n2++;
        }
        vector<int> res;
        if (n1 > n / 3) res.push_back(c1);
        if (n2 > n / 3) res.push_back(c2);
        return res;
    }
};
