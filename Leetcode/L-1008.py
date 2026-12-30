# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def bstFromPreorder(self, preorder):
        if not preorder:
            return None
        root=TreeNode(preorder[0])
        left=[]
        right=[]
        for val in preorder[1:]:
            if(root.val>val):
                left.append(val)
            else:
                right.append(val)

        root.left=self.bstFromPreorder(left)
        root.right=self.bstFromPreorder(right)
        return root
        """
        :type preorder: List[int]
        :rtype: Optional[TreeNode]
        """
        