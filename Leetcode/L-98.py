# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):
        l=[]
        def inorder(temp):
            if(temp==None):
                return
            inorder(temp.left)
            l.append(temp.val)
            inorder(temp.right)
        inorder(root)

        for i in range(len(l)-1):
            if(l[i]>=l[i+1]):
                return False
        return True

        

        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        