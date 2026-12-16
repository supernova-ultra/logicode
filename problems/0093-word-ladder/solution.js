/**
 * @param {string} beginWord
 * @param {string} endWord
 * @param {string[]} wordList
 * @return {number}
 */
var ladderLength = function(beginWord, endWord, wordList) {
    const words = new Set(wordList);
    if (!words.has(endWord)) return 0;
    words.delete(beginWord);
    let level = [beginWord], steps = 1;
    const letters = 'abcdefghijklmnopqrstuvwxyz';
    while (level.length > 0) {
        const next = [];
        for (const w of level) {
            for (let i = 0; i < w.length; i++) {
                const head = w.slice(0, i), tail = w.slice(i + 1);
                for (const ch of letters) {
                    const cand = head + ch + tail;
                    if (words.has(cand)) {
                        if (cand === endWord) return steps + 1;
                        words.delete(cand);
                        next.push(cand);
                    }
                }
            }
        }
        level = next;
        steps++;
    }
    return 0;
};
