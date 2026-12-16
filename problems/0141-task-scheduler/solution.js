/**
 * @param {character[]} tasks
 * @param {number} n
 * @return {number}
 */
var leastInterval = function(tasks, n) {
    const count = new Array(26).fill(0);
    for (const t of tasks) count[t.charCodeAt(0) - 65]++;
    const f = Math.max(...count);
    const m = count.filter(c => c === f).length;
    return Math.max(tasks.length, (f - 1) * (n + 1) + m);
};
