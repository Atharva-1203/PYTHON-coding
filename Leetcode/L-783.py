# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def minDiffInBST(self, root):
        arr=[]
        def inorder(r):
            if(r==None):
                return None
            inorder(r.left)
            arr.append(r.val)
            inorder(r.right)
        inorder(root)
        mini=float('inf')

        for i in range(1,len(arr)):
            mini=min(mini, arr[i]-arr[i-1])
        return mini
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        