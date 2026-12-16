class Solution {
public:
    int eraseOverlapIntervals(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
        int kept = 0;
        long long end = LLONG_MIN;
        for (auto& it : intervals) {
            if (it[0] >= end) {
                kept++;
                end = it[1];
            }
        }
        return (int) intervals.size() - kept;
    }
};
