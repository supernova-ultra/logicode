class Solution {
public:
    string removeKdigits(string num, int k) {
        string st;
        for (char d : num) {
            while (k > 0 && !st.empty() && st.back() > d) {
                st.pop_back();
                k--;
            }
            st.push_back(d);
        }
        st.resize(st.size() - k);
        size_t start = st.find_first_not_of('0');
        return start == string::npos ? "0" : st.substr(start);
    }
};
