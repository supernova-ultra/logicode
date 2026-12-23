/**
 * @param {string} pattern
 * @param {string} s
 * @return {boolean}
 */
var wordPattern = function(pattern, s) {
    const words = s.split(" ");
    if (words.length !== pattern.length) return false;
    const word = new Map(), letter = new Map();
    for (let i = 0; i < words.length; i++) {
        const c = pattern[i], w = words[i];
        if (!word.has(c)) word.set(c, w);
        if (!letter.has(w)) letter.set(w, c);
        if (word.get(c) !== w || letter.get(w) !== c) return false;
    }
    return true;
};
