/**
 * @param {number[][]} isConnected
 * @return {number}
 */
var findCircleNum = function(isConnected) {
    const n = isConnected.length;
    const seen = new Array(n).fill(false);
    const visit = (city) => {
        seen[city] = true;
        for (let other = 0; other < n; other++) {
            if (isConnected[city][other] === 1 && !seen[other]) visit(other);
        }
    };
    let provinces = 0;
    for (let i = 0; i < n; i++) {
        if (!seen[i]) {
            provinces++;
            visit(i);
        }
    }
    return provinces;
};
