class Solution {
    public String replaceWords(String[] dictionary, String sentence) {
        int[][] next = new int[100 * 1000 + 2][];
        boolean[] end = new boolean[100 * 1000 + 2];
        next[0] = new int[26];
        int size = 1;
        for (String root : dictionary) {
            int node = 0;
            for (int i = 0; i < root.length(); i++) {
                int c = root.charAt(i) - 'a';
                if (next[node][c] == 0) {
                    next[size] = new int[26];
                    next[node][c] = size++;
                }
                node = next[node][c];
            }
            end[node] = true;
        }
        StringBuilder sb = new StringBuilder();
        int n = sentence.length(), start = 0;
        while (start < n) {
            int stop = sentence.indexOf(' ', start);
            if (stop < 0) stop = n;
            int node = 0, cut = stop;
            for (int i = start; i < stop; i++) {
                node = next[node][sentence.charAt(i) - 'a'];
                if (node == 0) break;
                if (end[node]) { cut = i + 1; break; }
            }
            if (sb.length() > 0) sb.append(' ');
            sb.append(sentence, start, cut);
            start = stop + 1;
        }
        return sb.toString();
    }
}
