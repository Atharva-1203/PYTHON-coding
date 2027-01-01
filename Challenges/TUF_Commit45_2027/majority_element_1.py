class Solution:
    def majorityElement(self, nums):
        if(len(nums)==1):
            return nums[0]
        candidate=None
        count=0
        for num in nums:
            if count==0:
                candidate=num
            if num==candidate:
                count+=1
            else:
                count-=1
        return candidate