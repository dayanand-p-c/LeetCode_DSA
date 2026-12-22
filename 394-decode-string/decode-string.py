class Solution(object):
    def decodeString(self, s):
        stack=[]
        for ch in s:
            if ch!=']':
                stack.append(ch)
            else:
                ts=''
                while stack[-1]!='[':
                    ts=stack.pop()+ts
                stack.pop()
                k=''
                while stack and stack[-1].isdigit():
                    k=stack.pop()+k
                k=int(k)
                stack.append(k*ts)
        return ''.join(stack)


        
                
        
        