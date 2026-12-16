/**
 * @param {number[][]} intervals
 * @param {number[]} queries
 * @return {number[]}
 */
var minInterval = function(intervals, queries) {
    // Binary min-heap of [size, right].
    const heap = [];
    const less = (a, b) => a[0] !== b[0] ? a[0] < b[0] : a[1] < b[1];
    const push = (x) => {
        heap.push(x);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (!less(heap[i], heap[p])) break;
            [heap[i], heap[p]] = [heap[p], heap[i]];
            i = p;
        }
    };
    const pop = () => {
        const last = heap.pop();
        if (heap.length) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = l + 1;
                let m = i;
                if (l < heap.length && less(heap[l], heap[m])) m = l;
                if (r < heap.length && less(heap[r], heap[m])) m = r;
                if (m === i) break;
                [heap[i], heap[m]] = [heap[m], heap[i]];
                i = m;
            }
        }
    };
    const iv = intervals.slice().sort((a, b) => a[0] - b[0]);
    const order = queries.map((_, j) => j).sort((a, b) => queries[a] - queries[b]);
    const ans = new Array(queries.length).fill(-1);
    let i = 0;
    for (const j of order) {
        const x = queries[j];
        while (i < iv.length && iv[i][0] <= x) {
            push([iv[i][1] - iv[i][0] + 1, iv[i][1]]);
            i++;
        }
        while (heap.length && heap[0][1] < x) pop();
        if (heap.length) ans[j] = heap[0][0];
    }
    return ans;
};
