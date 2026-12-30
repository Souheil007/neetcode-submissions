class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        mem = {}
        def dfs(i) : 
            if i == n:
                return 1
            if s[i] == '0':
                return 0
            if i == n - 1:
                return 1
            if i in mem : 
                return mem[i]
            if int(s[i])==1 or int(s[i])==2 and int(s[i+1])<=6:
                mem[i] = dfs(i+1) + dfs(i+2) 
                return mem[i]
            mem[i] = dfs(i+1)
            return mem[i]
        return dfs(0)