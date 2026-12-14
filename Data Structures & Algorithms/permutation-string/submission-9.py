class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = {}
        for i in s1:
            if i not in m:
                m[i] = 1
            else:
                m[i] += 1
                
        m2 = m.copy()
        count = 0
        i = 0
        start = 0  
        
        while i < len(s2):
            x = s2[i]
            if x not in m or m2[x] == 0:
                m2 = m.copy()  
                count = 0
                start += 1    
                i = start     
            elif m2[x] > 0:
                m2[x] -= 1
                count += 1
                if count == len(s1):
                    return True
                i += 1
                
        return False
