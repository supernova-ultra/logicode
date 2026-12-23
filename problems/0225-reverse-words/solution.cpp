class Solution {
public:
    string reverseWords(string s) {
        stringstream in(s);
        vector<string> words;
        string w;
        while (in >> w) words.push_back(w);     // >> skips any number of spaces
        string result;
        for (int i = (int)words.size() - 1; i >= 0; i--) {
            result += words[i];
            if (i > 0) result += ' ';
        }
        return result;
    }
};
