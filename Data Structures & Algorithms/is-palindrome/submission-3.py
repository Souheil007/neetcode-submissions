class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        new =""
        
        for c in s :
            if c.isalnum() : 
                new +=c

        i =0
        k = len(new)-1
        while i<k : 
            if new[i]!=new[k] : 
                return False
            i+=1
            k-=1
        return True