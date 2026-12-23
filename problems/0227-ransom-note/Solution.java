class Solution {
    public boolean canConstruct(String ransomNote, String magazine) {
        int[] left = new int[26];
        for (char c : magazine.toCharArray()) left[c - 'a']++;
        for (char c : ransomNote.toCharArray()) {
            if (--left[c - 'a'] < 0) return false;
        }
        return true;
    }
}
