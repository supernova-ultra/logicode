class Solution {
public:
    bool isNStraightHand(vector<int>& hand, int groupSize) {
        if (hand.size() % groupSize != 0) return false;
        map<long long, int> count;
        for (int x : hand) count[x]++;
        for (auto& [x, c0] : count) {
            int c = c0;
            if (c == 0) continue;
            for (long long y = x; y < x + groupSize; y++) {
                auto it = count.find(y);
                if (it == count.end() || it->second < c) return false;
                it->second -= c;
            }
        }
        return true;
    }
};
