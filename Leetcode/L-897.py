# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def increasingBST(self, root):
        if(root==None):
            return None
        arr=[]
        def inorder(r):
            if(r==None):
                return None
            inorder(r.left)
            arr.append(r.val)
            inorder(r.right)
        inorder(root)
        arr.sort()
        head=TreeNode(arr[0])
        temp=head
        for i in range(1,len(arr)):
            temp.right=TreeNode(arr[i])
            temp=temp.right
        return head




        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        