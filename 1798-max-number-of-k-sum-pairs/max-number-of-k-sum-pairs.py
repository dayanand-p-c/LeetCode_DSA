class Solution(object):
    def maxOperations(self, nums, k):
        nums.sort()
        i=0
        j=len(nums)-1
        count=0
        while i<j:
            pair=nums[i]+nums[j]
            if pair==k:
                i+=1
                count+=1
                j-=1
            elif pair<k:
                i+=1
            else:
                j-=1
        return count
        