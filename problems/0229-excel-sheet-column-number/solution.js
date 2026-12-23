/**
 * @param {string} columnTitle
 * @return {number}
 */
var titleToNumber = function(columnTitle) {
    let n = 0;
    for (const c of columnTitle) {
        n = n * 26 + (c.charCodeAt(0) - 64);
    }
    return n;
};
