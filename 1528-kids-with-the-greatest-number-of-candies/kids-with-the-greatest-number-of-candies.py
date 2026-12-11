class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        result=[]
        maximum=max(candies)
        for x in candies:
            result.append(x + extraCandies >= maximum)
        return result
