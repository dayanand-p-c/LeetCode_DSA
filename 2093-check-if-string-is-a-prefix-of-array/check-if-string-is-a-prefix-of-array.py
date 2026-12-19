class Solution(object):
    def isPrefixString(self, s, words):
        prefix=''
        for i in range(len(words)):
            prefix=prefix+words[i]
            if prefix==s:
                return True
        return False
        