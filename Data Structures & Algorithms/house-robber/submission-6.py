class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        mem = {}
        def dfs(i):
            if i >=n : 
                return 0
            if i in mem : 
                return mem[i]
            mem[i] = max(nums[i]+dfs(i+2),dfs(i+1))  
            return mem[i]
        return max(dfs(0),dfs(1))
