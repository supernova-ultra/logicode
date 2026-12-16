class Solution {
public:
    bool carPooling(vector<vector<int>>& trips, int capacity) {
        vector<pair<int, int>> events;
        events.reserve(trips.size() * 2);
        for (auto& t : trips) {
            events.push_back({t[1], t[0]});
            events.push_back({t[2], -t[0]});
        }
        sort(events.begin(), events.end());
        long long load = 0;
        for (auto& [pos, change] : events) {
            load += change;
            if (load > capacity) return false;
        }
        return true;
    }
};
