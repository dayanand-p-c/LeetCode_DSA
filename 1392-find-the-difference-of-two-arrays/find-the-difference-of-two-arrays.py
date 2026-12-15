class Solution(object):
    def findDifference(self, nums1, nums2):
        ans0=list(dict.fromkeys(nums1))
        ans1=list(dict.fromkeys(nums2))
        answer0=[]
        answer1=[]
        for x in ans0:
            if x not in ans1:
                answer0.append(x)
        for y in ans1:
            if y not in ans0:
                answer1.append(y)
        return [answer0,answer1]


            
            