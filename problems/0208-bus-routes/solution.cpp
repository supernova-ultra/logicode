class Solution {
public:
    int numBusesToDestination(vector<vector<int>>& routes, int source, int target) {
        if (source == target) return 0;
        unordered_map<int, vector<int>> busesAt;
        for (int b = 0; b < (int) routes.size(); b++)
            for (int stop : routes[b]) busesAt[stop].push_back(b);
        vector<int> dist(routes.size(), 0);
        deque<int> queue;
        for (int b : busesAt[source]) {
            dist[b] = 1;
            queue.push_back(b);
        }
        unordered_set<int> seenStop{source};
        while (!queue.empty()) {
            int b = queue.front();
            queue.pop_front();
            for (int stop : routes[b]) {
                if (stop == target) return dist[b];
                if (!seenStop.insert(stop).second) continue;
                for (int nb : busesAt[stop]) {
                    if (!dist[nb]) {
                        dist[nb] = dist[b] + 1;
                        queue.push_back(nb);
                    }
                }
            }
        }
        return -1;
    }
};
