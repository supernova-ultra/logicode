class Solution {
    pair<int, int> dfs(TreeNode* node) {
        if (!node) return {0, 0};
        auto [lt, ls] = dfs(node->left);
        auto [rt, rs] = dfs(node->right);
        return {node->val + ls + rs, max(lt, ls) + max(rt, rs)};
    }

public:
    int rob(TreeNode* root) {
        auto [t, s] = dfs(root);
        return max(t, s);
    }
};
