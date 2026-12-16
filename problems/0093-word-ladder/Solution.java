class Solution {
    public int ladderLength(String beginWord, String endWord, String[] wordList) {
        Set<String> words = new HashSet<>(Arrays.asList(wordList));
        if (!words.contains(endWord)) return 0;
        words.remove(beginWord);
        List<String> level = new ArrayList<>();
        level.add(beginWord);
        int steps = 1;
        while (!level.isEmpty()) {
            List<String> next = new ArrayList<>();
            for (String w : level) {
                char[] cs = w.toCharArray();
                for (int i = 0; i < cs.length; i++) {
                    char orig = cs[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == orig) continue;
                        cs[i] = ch;
                        String cand = new String(cs);
                        if (words.remove(cand)) {
                            if (cand.equals(endWord)) return steps + 1;
                            next.add(cand);
                        }
                    }
                    cs[i] = orig;
                }
            }
            level = next;
            steps++;
        }
        return 0;
    }
}
