class Solution(object):
    def closeStrings(self, word1, word2):
        freq1={}
        freq2={}
        w1=list(word1)
        w2=list(word2)
        for x in w1:
            freq1[x]=freq1.get(x,0)+1
        for y in w2:
            freq2[y]=freq2.get(y,0)+1
        
        return(len(w1)==len(w2) and sorted(freq1.keys())==sorted(freq2.keys()) 
        and sorted(freq1.values())==sorted(freq2.values())) 