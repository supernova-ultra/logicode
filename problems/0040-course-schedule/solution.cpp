class Solution {
public:
    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>> next(numCourses);
        vector<int> indeg(numCourses, 0);
        for (auto& p : prerequisites) {
            next[p[1]].push_back(p[0]);
            indeg[p[0]]++;
        }
        queue<int> q;
        for (int c = 0; c < numCourses; c++) if (indeg[c] == 0) q.push(c);
        int done = 0;
        while (!q.empty()) {
            int c = q.front();
            q.pop();
            done++;
            for (int a : next[c]) {
                if (--indeg[a] == 0) q.push(a);
            }
        }
        return done == numCourses;
    }
};
