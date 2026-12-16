class Solution {
    public int leastInterval(char[] tasks, int n) {
        int[] count = new int[26];
        for (char t : tasks) count[t - 'A']++;
        int f = 0, m = 0;
        for (int c : count) f = Math.max(f, c);
        for (int c : count) if (c == f) m++;
        return Math.max(tasks.length, (f - 1) * (n + 1) + m);
    }
}
