class Solution(object):
    def maxProfit(self, prices):
        minprice=float('inf')
        maxpro=0
        for i in prices:
            minprice=min(minprice,i)
            profit=i-minprice
            maxpro=max(maxpro,profit)
        return maxpro
        