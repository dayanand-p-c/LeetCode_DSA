class Solution(object):
    def checkDivisibility(self, n):
        org=n
        digitsum=0
        digitproduct=1
        while n!=0:
            digitsum+=n%10
            digitproduct*=n%10
            n=n//10
        return org%(digitsum+digitproduct)==0
        