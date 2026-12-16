/**
 * @param {number} numCourses
 * @param {number[][]} prerequisites
 * @return {boolean}
 */
var canFinish = function(numCourses, prerequisites) {
    const next = Array.from({ length: numCourses }, () => []);
    const indeg = new Array(numCourses).fill(0);
    for (const [a, b] of prerequisites) {
        next[b].push(a);
        indeg[a]++;
    }
    const q = [];
    for (let c = 0; c < numCourses; c++) if (indeg[c] === 0) q.push(c);
    let head = 0;
    while (head < q.length) {
        const c = q[head++];
        for (const a of next[c]) {
            if (--indeg[a] === 0) q.push(a);
        }
    }
    return q.length === numCourses;
};
