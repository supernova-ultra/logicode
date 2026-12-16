class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index = {v: i for i, v in enumerate(inorder)}
        p = 0

        def build(lo, hi):
            nonlocal p
            if lo > hi:
                return None
            root = TreeNode(preorder[p])
            p += 1
            k = index[root.val]
            root.left = build(lo, k - 1)
            root.right = build(k + 1, hi)
            return root

        return build(0, len(inorder) - 1)
