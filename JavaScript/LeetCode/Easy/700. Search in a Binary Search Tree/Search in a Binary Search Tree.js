//  재귀
function searchBST(root, val){
    if(!root) return null;
    
    if(root.val === val) return root;
    if(root.val < val) return searchBST(root.right, val);
    else return searchBST(root.left, val)
}

// // 반복
// function searchBST(root, val){
//     if(!root) return null;

//     let key = root;
//     while(key){
//         if(key.val===val) return key;
//         if(key.val < val) key = key.right;
//         else key = key.left;
//     }
//     return null;
// }