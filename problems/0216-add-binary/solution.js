/**
 * @param {string} a
 * @param {string} b
 * @return {string}
 */
var addBinary = function(a, b) {
    let i = a.length - 1, j = b.length - 1, carry = 0;
    const out = [];
    while (i >= 0 || j >= 0 || carry > 0) {
        let sum = carry;
        if (i >= 0) sum += Number(a[i--]);
        if (j >= 0) sum += Number(b[j--]);
        out.push(sum % 2);
        carry = sum >> 1;
    }
    return out.reverse().join('');
};
