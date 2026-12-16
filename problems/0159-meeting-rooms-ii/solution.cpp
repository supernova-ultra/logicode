class Solution {
public:
    int minMeetingRooms(vector<vector<int>>& intervals) {
        vector<int> starts, ends;
        for (auto& v : intervals) {
            starts.push_back(v[0]);
            ends.push_back(v[1]);
        }
        sort(starts.begin(), starts.end());
        sort(ends.begin(), ends.end());
        int busy = 0, best = 0, j = 0;
        for (int s : starts) {
            while (ends[j] <= s) {
                busy--;
                j++;
            }
            busy++;
            best = max(best, busy);
        }
        return best;
    }
};
