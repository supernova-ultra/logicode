/**
 * @param {string[]} dictionary
 * @param {string} sentence
 * @return {string}
 */
var replaceWords = function(dictionary, sentence) {
    const trie = { end: false, kids: {} };
    for (const root of dictionary) {
        let node = trie;
        for (const ch of root) {
            if (!node.kids[ch]) node.kids[ch] = { end: false, kids: {} };
            node = node.kids[ch];
        }
        node.end = true;
    }
    return sentence.split(" ").map(word => {
        let node = trie;
        for (let i = 0; i < word.length; i++) {
            node = node.kids[word[i]];
            if (!node) return word;
            if (node.end) return word.slice(0, i + 1);
        }
        return word;
    }).join(" ");
};
