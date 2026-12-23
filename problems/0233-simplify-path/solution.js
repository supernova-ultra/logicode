/**
 * @param {string} path
 * @return {string}
 */
var simplifyPath = function(path) {
    const stack = [];
    for (const part of path.split("/")) {
        if (part === "..") stack.pop();             // pop on an empty array does nothing
        else if (part !== "" && part !== ".") stack.push(part);
    }
    return "/" + stack.join("/");
};
