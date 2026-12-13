class Solution(object):
    def replaceDigits(self, s):
        l=list(s)
        for i,x in enumerate(l):
            if x.isdigit() and i%2!=0:
                l[i]=chr(ord(l[i-1])+int(x))
        return ''.join(l)