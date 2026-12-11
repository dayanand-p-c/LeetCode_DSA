class Solution(object):
    def reverseVowels(self, s):
        left=0
        right=len(s)-1
        lst=list(s)
        vowels=['a','e','i','o','u','A','E','I','O','U']
        while left<right:
            if lst[left] not in vowels:
                left+=1
                continue
            elif lst[right] not in vowels:
                right-=1
                continue
            else:
                lst[left], lst[right] = lst[right], lst[left]
                left+=1
                right-=1
        return ''.join(lst)


        