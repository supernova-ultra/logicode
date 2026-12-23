/**
 * @param {string} s
 * @return {number}
 */
var calculate = function(s) {
    let result = 0, sign = 1, number = 0;
    const stack = [];
    for (const c of s) {
        if (c >= '0' && c <= '9') {
            number = number * 10 + Number(c);
        } else if (c === '+' || c === '-') {
            result += sign * number;
            number = 0;
            sign = c === '+' ? 1 : -1;
        } else if (c === '(') {
            stack.push([result, sign]);
            result = 0;
            sign = 1;
        } else if (c === ')') {
            result += sign * number;
            number = 0;
            const [before, outer] = stack.pop();
            result = before + outer * result;
            sign = 1;
        }
    }
    return (result + sign * number) || 0;            // turns -0 into 0
};
