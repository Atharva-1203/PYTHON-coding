class Solution(object):
    def findCenter(self, edges):
        t=edges[0]
        w=edges[1]
        if(t[0]==w[0] or t[0]==w[1]):
            return t[0]
        else:
            return t[1]

        """
        :type edges: List[List[int]]
        :rtype: int
        """
        