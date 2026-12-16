class Solution:
    def lowestCommonAncestor(self, root: Optional[TreeNode], p: int, q: int) -> int:
        def find(node):
            if node is None or node.val == p or node.val == q:
                return node
            l, r = find(node.left), find(node.right)
            if l and r:
                return node
            return l or r

        return find(root).val
