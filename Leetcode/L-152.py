class Solution(object):
    def maxProduct(self, nums):
        maxp=nums[0]
        minp=nums[0]
        ans=nums[0]

        for num in nums[1:]:
            if num<0:
                maxp,minp=minp,maxp
            maxp=max(maxp*num,num)
            minp=min(minp*num,num)
            ans=max(maxp,ans)
        return ans
        """
        :type nums: List[int]
        :rtype: int
        """
        