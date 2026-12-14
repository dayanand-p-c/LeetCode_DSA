class Solution(object):
    def findMaxAverage(self, nums, k):
        Sum=0
        maxsum=0
        for i in range(k):
            Sum+=nums[i]
            maxsum=Sum
        for i in range(k,len(nums)):
            Sum=Sum-nums[i-k]+nums[i]
            if (Sum>=maxsum):
                maxsum=Sum
        return maxsum/float(k)
        
            






        