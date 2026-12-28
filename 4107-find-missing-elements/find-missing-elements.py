class Solution(object):
    def findMissingElements(self, nums):
        resarr=[]
        for i in range(min(nums),max(nums)+1):
            if i not in nums:
                resarr.append((i))
        return resarr

        