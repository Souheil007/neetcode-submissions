class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        summ = 0
        def dfs():
            nonlocal summ
            if len(subset)>=len(nums): 
                res.append(subset.copy())
                return
            
            for i in nums :
                if i in subset : 
                    continue 
                subset.append(i)
                dfs()
                subset.pop()
        dfs()
        return res