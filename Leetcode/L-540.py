class Solution(object):
    def singleNonDuplicate(self, nums):
        low=0
        high=len(nums)-1

        if(len(nums)==1):
            return nums[0]
        if(nums[0]!=nums[1]):
            return nums[0]
        if(nums[high]!=nums[high-1]):
            return nums[high]

        low=1
        high=len(nums)-2
        while(low<=high):
            mid=low+((high-low)//2)
            if(nums[mid]!=nums[mid+1] and nums[mid]!=nums[mid-1]):
                return nums[mid]
            elif((mid%2==1 and nums[mid-1]==nums[mid]) or (mid%2==0 and nums[mid]==nums[mid+1])):
                low=mid+1
            else:
                high=mid-1
        return -1
        """
        :type nums: List[int]
        :rtype: int
        """
        