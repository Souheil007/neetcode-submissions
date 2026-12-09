class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        if len(s)==1: 
            return False
        stack.append(s[0]) 
        a = ["(","{","["]
        b = [")","}","]"]
        m = {")":"(","}":"{","]":"["}
        for i in range(1,len(s)) : 
            p = s[i]
            if s[i] in b : 
                if len(stack)==0 : 
                    return False
                elif stack[-1]!= m[p] :
                    return False
                else :
                    stack.pop()
            else : 
                stack.append(s[i])
        if len(stack) ==0 : 
            return True
        else : 
            return False
