class Solution {
public:
    string simplifyPath(string path) {
        vector<string> stack;
        stringstream in(path);
        string part;
        while (getline(in, part, '/')) {
            if (part == "..") {
                if (!stack.empty()) stack.pop_back();
            } else if (!part.empty() && part != ".") {
                stack.push_back(part);
            }
        }
        string result;
        for (auto& s : stack) result += "/" + s;
        return result.empty() ? "/" : result;
    }
};
