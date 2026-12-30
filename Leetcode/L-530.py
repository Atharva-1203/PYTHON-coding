# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def getMinimumDifference(self, root):
        ino=[]
        def inorder(r):
            if(r==None):
                return None
            inorder(r.left)
            ino.append(r.val)
            inorder(r.right)
        inorder(root)
        ans = float('inf')
        for i in range(0,len(ino)-1):
            ans = min(ans, abs(ino[i]-ino[i+1]))

        
        return ans

        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        