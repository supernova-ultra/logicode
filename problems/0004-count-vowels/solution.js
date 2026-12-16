/**
 * @param {string} s
 * @return {number}
 */
var countVowels = function(s) {
    let count = 0;
    for (const c of s) {
        if ("aeiou".includes(c.toLowerCase())) {
            count++;
        }
    }
    return count;
};
