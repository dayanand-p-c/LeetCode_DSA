class Solution(object):
    def firstMatchingIndex(self, s):
        for i in range(0,len(s)):
            if s[i]==s[len(s)-i-1]:
                return i
        return -1
        