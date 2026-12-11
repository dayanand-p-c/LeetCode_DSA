class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        result=[]
        maximum=max(candies)
        for x in candies:
            if(x + extraCandies >= maximum):
                result.append(True)
            else:
                result.append(False)
        return result
