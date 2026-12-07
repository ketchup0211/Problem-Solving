function mergeTwoLists(list1, list2){
    if (!list1) return list2;
    if (!list2) return list1;
    
    let head1 = list1;
    let head2 = list2;

    let resHead = null;
    let tail = resHead;
    while(head1 !== null && head2 !== null){
        if(head1.val <= head2.val){
            if(!resHead) {
                resHead = head1;
                tail = resHead;
            }
            else {
                tail.next = head1;        
                tail = tail.next;
                }
            head1 = head1.next;
        }else{
            if(!resHead){
                 resHead = head2;
                 tail = resHead;
            }
            else {
                tail.next = head2;        
                tail = tail.next;
            }
            head2 = head2.next;
        }
    }
    if(!head1) tail.next = head2;
    else tail.next = head1;

    return resHead;
}