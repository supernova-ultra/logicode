class Solution {
public:
    int countVowels(string s) {
        int count = 0;
        for (char c : s) {
            char l = tolower(c);
            if (l == 'a' || l == 'e' || l == 'i' || l == 'o' || l == 'u') {
                count++;
            }
        }
        return count;
    }
};
