class Solution {
public:
    string replaceWords(vector<string>& dictionary, string sentence) {
        vector<array<int, 26>> next(1);
        next[0].fill(0);
        vector<bool> end(1, false);
        for (const string& root : dictionary) {
            int node = 0;
            for (char ch : root) {
                int c = ch - 'a';
                if (!next[node][c]) {
                    next[node][c] = next.size();
                    next.emplace_back();
                    next.back().fill(0);
                    end.push_back(false);
                }
                node = next[node][c];
            }
            end[node] = true;
        }
        string out;
        size_t n = sentence.size(), start = 0;
        while (start < n) {
            size_t stop = sentence.find(' ', start);
            if (stop == string::npos) stop = n;
            int node = 0;
            size_t cut = stop;
            for (size_t i = start; i < stop; i++) {
                node = next[node][sentence[i] - 'a'];
                if (!node) break;
                if (end[node]) { cut = i + 1; break; }
            }
            if (!out.empty()) out += ' ';
            out.append(sentence, start, cut - start);
            start = stop + 1;
        }
        return out;
    }
};
