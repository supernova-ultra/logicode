class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2) return false;
        int target = total / 2;
        vector<bool> can(target + 1, false);
        can[0] = true;
        for (int x : nums) {
            for (int s = target; s >= x; s--) {
                if (can[s - x]) can[s] = true;
            }
        }
        return can[target];
    }
};
