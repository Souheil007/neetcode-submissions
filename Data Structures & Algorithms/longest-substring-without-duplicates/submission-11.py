class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        m ={}
        templen =0
        maxlen = 0
        for i in s : 
            if i in m :
                maxlen = max(maxlen , templen) 
                m = {}
                m[i]=1
                templen = 1
            else : 
                templen +=1
                m[i]=1
        return max(maxlen,templen) 

    def lengthOfLongestSubstring(self, s: str) -> int:
        mini = 0
        maxi = 0
        maxlen= 0
        templen = 0
        m= {}
        for i in range(0,len(s)) : 
            x = s[i]
            if x not in m or (x in m and m[x] < mini ):
                m[x] = i
                maxi = i
                templen = maxi - mini +1
            else :
                maxlen = max(templen , maxlen)
                mini = m[x]+1
                m[x] = i
        return max(maxlen,templen)

    