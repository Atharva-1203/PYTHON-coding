# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def sortedListToBST(self, head):
        if(head==None):
            return None
        if(head.next==None):
            return TreeNode(head.val)
        
        arr=[]
        while(head):
            arr.append(head.val)
            head=head.next

        def construct(array,left,right):
            if left>right:
                return None
            mid=left+((right-left)//2)
            root=TreeNode(array[mid])
            root.left=construct(array,left,mid-1)
            root.right=construct(array,mid+1,right)
            return root
        return construct(arr,0,len(arr)-1)
       


        """
        :type head: Optional[ListNode]
        :rtype: Optional[TreeNode]
        """
        