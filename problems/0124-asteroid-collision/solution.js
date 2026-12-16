/**
 * @param {number[]} asteroids
 * @return {number[]}
 */
var asteroidCollision = function(asteroids) {
    const st = [];
    for (const a of asteroids) {
        let alive = true;
        while (alive && a < 0 && st.length && st[st.length - 1] > 0) {
            const top = st[st.length - 1];
            if (top < -a) {
                st.pop();
                continue;
            }
            if (top === -a) st.pop();
            alive = false;
        }
        if (alive) st.push(a);
    }
    return st;
};
