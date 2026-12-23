class Solution {
public:
    int secondLargest(vector<int>& nums) {
        int first = -1, second = -1;
        for (int x : nums) {
            if (x > first) {
                second = first;
                first = x;
            } else if (x > second && x < first) {
                second = x;
            }
        }
        return second;
    }
};
