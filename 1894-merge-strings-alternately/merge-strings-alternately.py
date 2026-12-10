class Solution(object):
    def mergeAlternately(self, word1, word2):
        a=min(len(word1),len(word2))
        c=[]
        for i in range(a):
                c.append(word1[i])
                c.append(word2[i])
        s1=''.join(c)
        res = s1 + word1[a:] +word2[a:]
        return res
            


        