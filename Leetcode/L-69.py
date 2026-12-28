class Solution(object):
    def mySqrt(self, x):
        low=0
        high=x
        ans=1
        while(low<=high):
            mid=low+((high-low)//2)
            if(mid*mid==x):
                return mid
            elif(mid*mid<x):
                
                ans=mid
                low=mid+1
            else:
                high=mid-1
                
        return ans
        """
        :type x: int
        :rtype: int
        """
        