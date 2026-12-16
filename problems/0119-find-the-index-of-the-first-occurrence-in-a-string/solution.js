/**
 * @param {string} haystack
 * @param {string} needle
 * @return {number}
 */
var strStr = function(haystack, needle) {
    const m = needle.length;
    const pi = new Int32Array(m);
    for (let j = 1, k = 0; j < m; j++) {
        while (k > 0 && needle[j] !== needle[k]) k = pi[k - 1];
        if (needle[j] === needle[k]) k++;
        pi[j] = k;
    }
    for (let i = 0, k = 0; i < haystack.length; i++) {
        while (k > 0 && haystack[i] !== needle[k]) k = pi[k - 1];
        if (haystack[i] === needle[k]) k++;
        if (k === m) return i - m + 1;
    }
    return -1;
};
