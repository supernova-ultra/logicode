class Solution {
public:
    int openLock(vector<string>& deadends, string target) {
        vector<int> dist(10000, -1);
        vector<bool> blocked(10000, false);
        for (auto& d : deadends) blocked[stoi(d)] = true;
        if (blocked[0]) return -1;
        int goal = stoi(target);
        queue<int> q;
        q.push(0);
        dist[0] = 0;
        const int pw[] = {1000, 100, 10, 1};
        while (!q.empty()) {
            int s = q.front();
            q.pop();
            if (s == goal) return dist[s];
            for (int p : pw) {
                int digit = s / p % 10;
                for (int nd : {(digit + 1) % 10, (digit + 9) % 10}) {
                    int next = s + (nd - digit) * p;
                    if (!blocked[next] && dist[next] < 0) {
                        dist[next] = dist[s] + 1;
                        q.push(next);
                    }
                }
            }
        }
        return -1;
    }
};
