# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def kthSmallest(self, root, k):

        def inorder(temp,l):
            if(temp==None):
                return 
            inorder(temp.left,l)
            l.append(temp.val)
            inorder(temp.right,l)


        li=[]
        inorder(root,li)
        return li[k-1]
        
                
        """
        :type root: Optional[TreeNode]
        :type k: int
        :rtype: int
        """
        