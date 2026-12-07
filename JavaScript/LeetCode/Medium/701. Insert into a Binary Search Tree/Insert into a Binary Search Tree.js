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
 * @param {number} val
 * @return {TreeNode}
 */
function insertIntoBST(root, val){
    const node = new TreeNode(val);

    if(!root){
        root = node;
    }else{
        let key = root;
        while(true){
            if(key.val < node.val){
                if(!key.right){
                    key.right = node;
                    break;
                }
                else key = key.right;
            }else{
                if(!key.left){
                     key.left = node;
                     break;
                }
                else key = key.left;
            }
        }
    }
    return root;
}