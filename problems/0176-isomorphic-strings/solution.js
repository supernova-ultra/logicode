/**
 * @param {string} s
 * @param {string} t
 * @return {boolean}
 */
var isIsomorphic = function(s, t) {
    const st = new Map(), ts = new Map();
    for (let i = 0; i < s.length; i++) {
        const a = s[i], b = t[i];
        if (st.has(a) && st.get(a) !== b) return false;
        if (ts.has(b) && ts.get(b) !== a) return false;
        st.set(a, b);
        ts.set(b, a);
    }
    return true;
};
