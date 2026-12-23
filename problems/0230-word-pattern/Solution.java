class Solution {
    public boolean wordPattern(String pattern, String s) {
        String[] words = s.split(" ");
        if (words.length != pattern.length()) return false;
        Map<Character, String> word = new HashMap<>();
        Map<String, Character> letter = new HashMap<>();
        for (int i = 0; i < words.length; i++) {
            char c = pattern.charAt(i);
            String w = words[i];
            word.putIfAbsent(c, w);
            letter.putIfAbsent(w, c);
            if (!word.get(c).equals(w) || letter.get(w) != c) return false;
        }
        return true;
    }
}
