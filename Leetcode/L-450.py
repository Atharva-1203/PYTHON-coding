# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def deleteNode(self, root, key):

        if root==None:
            return None
        
        if key>root.val:
            root.right=self.deleteNode(root.right,key)
        elif key<root.val:
            root.left=self.deleteNode(root.left,key)
        else:
            if(root.left==None):
                return root.right
            elif(root.right==None):
                return root.left
            temp=root.right
            while temp.left:
                temp=temp.left
            root.val=temp.val
            root.right=self.deleteNode(root.right,temp.val)
        return root
        """
        :type root: Optional[TreeNode]
        :type key: int
        :rtype: Optional[TreeNode]
        """
        