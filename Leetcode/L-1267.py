class Solution(object):
    def countServers(self, grid):
        m=len(grid)
        n=len(grid[0])
        rows=[0]*m
        col=[0]*n
        for i in range(m):
            for j in range(n):
                if(grid[i][j]==1):
                    rows[i]+=1
                    col[j]+=1
        ans=0
        for i in range(m):
            for j in range(n):
                if(grid[i][j]==1) and (rows[i]>1 or col[j]>1):
                    ans+=1
        return ans
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        