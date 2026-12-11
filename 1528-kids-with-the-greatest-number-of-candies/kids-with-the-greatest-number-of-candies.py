class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        result=[]
        for x in candies:
            if(x + extraCandies >= max(candies)):
                result.append(True)
            else:
                result.append(False)
        return result
