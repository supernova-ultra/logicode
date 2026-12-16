class Solution {
public:
    int leastInterval(vector<char>& tasks, int n) {
        int count[26] = {};
        for (char t : tasks) count[t - 'A']++;
        int f = *max_element(count, count + 26);
        int m = count_if(count, count + 26, [&](int c) { return c == f; });
        return max((int) tasks.size(), (f - 1) * (n + 1) + m);
    }
};
