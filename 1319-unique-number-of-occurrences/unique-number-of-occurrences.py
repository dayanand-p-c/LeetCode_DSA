class Solution(object):
    def uniqueOccurrences(self, arr):
        freq={}
        for x in arr:
            freq[x]=freq.get(x,0)+1
        return (len(list(freq.values()))==len((set(freq.values()))))
            