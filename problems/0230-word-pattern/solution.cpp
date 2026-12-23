class Solution {
public:
    bool wordPattern(string pattern, string s) {
        stringstream in(s);
        vector<string> words;
        string w;
        while (in >> w) words.push_back(w);
        if (words.size() != pattern.size()) return false;
        unordered_map<char, string> word;
        unordered_map<string, char> letter;
        for (size_t i = 0; i < words.size(); i++) {
            auto a = word.emplace(pattern[i], words[i]).first;     // keeps the old value if there is one
            auto b = letter.emplace(words[i], pattern[i]).first;
            if (a->second != words[i] || b->second != pattern[i]) return false;
        }
        return true;
    }
};
