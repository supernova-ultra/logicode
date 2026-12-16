class Solution {
    vector<int> pre;
    unordered_map<int, int> index;
    int p = 0;

    TreeNode* build(int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* root = new TreeNode(pre[p++]);
        int k = index[root->val];
        root->left = build(lo, k - 1);
        root->right = build(k + 1, hi);
        return root;
    }

public:
    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        pre = preorder;
        for (int i = 0; i < (int) inorder.size(); i++) index[inorder[i]] = i;
        return build(0, (int) inorder.size() - 1);
    }
};
