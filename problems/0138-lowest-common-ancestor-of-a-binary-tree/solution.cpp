class Solution {
    TreeNode* find(TreeNode* node, int p, int q) {
        if (!node || node->val == p || node->val == q) return node;
        TreeNode* l = find(node->left, p, q);
        TreeNode* r = find(node->right, p, q);
        if (l && r) return node;
        return l ? l : r;
    }

public:
    int lowestCommonAncestor(TreeNode* root, int p, int q) {
        return find(root, p, q)->val;
    }
};
