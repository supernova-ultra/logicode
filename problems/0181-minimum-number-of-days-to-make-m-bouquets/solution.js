/**
 * @param {number[]} bloomDay
 * @param {number} m
 * @param {number} k
 * @return {number}
 */
var minDays = function(bloomDay, m, k) {
    if (m * k > bloomDay.length) return -1;
    const ok = (d) => {
        let bouquets = 0, run = 0;
        for (const b of bloomDay) {
            if (b <= d) {
                if (++run === k) { bouquets++; run = 0; }
            } else run = 0;
        }
        return bouquets >= m;
    };
    let lo = Infinity, hi = 0;
    for (const b of bloomDay) { lo = Math.min(lo, b); hi = Math.max(hi, b); }
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (ok(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
};
