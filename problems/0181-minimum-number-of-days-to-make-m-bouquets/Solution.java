class Solution {
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int b : bloomDay) {
            lo = Math.min(lo, b);
            hi = Math.max(hi, b);
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (ok(bloomDay, m, k, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean ok(int[] bloomDay, int m, int k, int d) {
        int bouquets = 0, run = 0;
        for (int b : bloomDay) {
            if (b <= d) {
                if (++run == k) {
                    bouquets++;
                    run = 0;
                }
            } else {
                run = 0;
            }
        }
        return bouquets >= m;
    }
}
