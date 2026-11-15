/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
void traverse(struct TreeNode* root, int* arr, int* size) {
    if (root == NULL) return;
    
    traverse(root->left, arr, size);
    arr[(*size)++] = root->val;
    traverse(root->right, arr, size);
}

int* inorderTraversal(struct TreeNode* root, int* returnSize) {
    int* result = (int*)malloc(101 * sizeof(int));
    *returnSize = 0;
    traverse(root, result, returnSize);
    return result;
}