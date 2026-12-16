class Solution {
public:
    int findMinArrowShots(vector<vector<int>>& points) {
        sort(points.begin(), points.end(), [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
        int count = 1;
        int arrow = points[0][1];
        for (auto& p : points) {
            if (p[0] > arrow) {
                count++;
                arrow = p[1];
            }
        }
        return count;
    }
};
