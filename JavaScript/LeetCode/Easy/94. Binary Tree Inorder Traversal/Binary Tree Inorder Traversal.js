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
function inorderTraversal(root){
    const traversal =[];
    
    //  null을 마주칠때까지 왼쪽으로 내려가
    //  갔다가 다시 올라와
    //  그러고 다시 오른쪽으로 가
    function visit(node){
        if(!node) return;
        visit(node.left);
        traversal.push(node.val);
        visit(node.right);
    }

    visit(root);
    return traversal;
    
}