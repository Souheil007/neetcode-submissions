class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        summ = 0
        candidates.sort()
        def dfs(i):
            nonlocal summ
            if summ == target: 
                res.append(subset.copy())
                return
            if i>=len(candidates) or summ>target:
                return 
            
            subset.append(candidates[i])
            summ += candidates[i]
            dfs(i+1)
            subset.pop()
            summ -= candidates[i]
            while i + 1 < len(candidates) and candidates[i + 1] == candidates[i]:
                i += 1
            dfs(i+1)
        dfs(0)
        return res