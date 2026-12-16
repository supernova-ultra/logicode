class Solution {
public:
    int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
        unordered_set<string> words(wordList.begin(), wordList.end());
        if (!words.count(endWord)) return 0;
        words.erase(beginWord);
        vector<string> level = {beginWord};
        int steps = 1;
        while (!level.empty()) {
            vector<string> next;
            for (string w : level) {
                for (size_t i = 0; i < w.size(); i++) {
                    char orig = w[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == orig) continue;
                        w[i] = ch;
                        if (words.erase(w)) {
                            if (w == endWord) return steps + 1;
                            next.push_back(w);
                        }
                    }
                    w[i] = orig;
                }
            }
            level = move(next);
            steps++;
        }
        return 0;
    }
};
