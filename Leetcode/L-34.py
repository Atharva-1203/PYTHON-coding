class Solution(object):
    def searchRange(self, nums, target):
        low=0
        high=len(nums)-1
        first=-1
        while(low<=high):
            mid=low+((high-low)//2)
            if(nums[mid]==target):
                first=mid
                high=mid-1
            elif(nums[mid]>target):
                high=mid-1
            else:
                low=mid+1
        low=0
        high=len(nums)-1
        last=-1
        while(low<=high):
            mid=low+((high-low)//2)
            if(nums[mid]==target):
                last=mid
                low=mid+1
            elif(nums[mid]>target):
                high=mid-1
            else:
                low=mid+1
            
        if(low==-1):
            ans=[-1,-1]
            return ans
        else:
            return [first,last]

        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        