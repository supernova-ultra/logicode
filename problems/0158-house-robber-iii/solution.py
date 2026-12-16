class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if node is None:
                return 0, 0
            lt, ls = dfs(node.left)
            rt, rs = dfs(node.right)
            return node.val + ls + rs, max(lt, ls) + max(rt, rs)

        return max(dfs(root))
