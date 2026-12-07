/**
 * Definition for a binary tree node.
 * function TreeNode(val, left, right) {
 *     this.val = (val===undefined ? 0 : val)
 *     this.left = (left===undefined ? null : left)
 *     this.right = (right===undefined ? null : right)
 * }
 */
/**
 * @param {TreeNode} root
 * @return {number[]}
 */
 function postorderTraversal(root) {
    const traversal = [];

    function visit(node){
        if(!node) return;
        visit(node.left);
        visit(node.right);
        traversal.push(node.val);
    }
    visit(root);
    return traversal;
    
};