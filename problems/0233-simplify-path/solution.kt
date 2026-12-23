class Solution {
    fun simplifyPath(path: String): String {
        val stack = ArrayList<String>()
        for (part in path.split("/")) {
            when (part) {
                "", "." -> {}
                ".." -> if (stack.isNotEmpty()) stack.removeAt(stack.size - 1)
                else -> stack.add(part)
            }
        }
        return "/" + stack.joinToString("/")
    }
}
