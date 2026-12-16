class Solution {
    public int openLock(String[] deadends, String target) {
        boolean[] seen = new boolean[10000];
        for (String d : deadends) seen[Integer.parseInt(d)] = true;
        if (seen[0]) return -1;
        int goal = Integer.parseInt(target);
        int[] queue = new int[10000], dist = new int[10000];
        int head = 0, tail = 0;
        queue[tail++] = 0;
        seen[0] = true;
        int[] pow = {1000, 100, 10, 1};
        while (head < tail) {
            int s = queue[head++];
            if (s == goal) return dist[s];
            for (int p : pow) {
                int digit = s / p % 10;
                for (int nd : new int[] {(digit + 1) % 10, (digit + 9) % 10}) {
                    int next = s + (nd - digit) * p;
                    if (!seen[next]) {
                        seen[next] = true;
                        dist[next] = dist[s] + 1;
                        queue[tail++] = next;
                    }
                }
            }
        }
        return -1;
    }
}
