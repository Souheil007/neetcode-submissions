from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        mem = {}
        
        def dfs(i, summ):
            if (i, summ) in mem:
                return mem[(i, summ)]

            if summ == amount: 
                return 0
            if summ > amount or i > n - 1: 
                return -1
            
            # 1. Take coin i
            summ += coins[i]
            take = dfs(i, summ)
            if take != -1:
                take += 1
            
            # 2. Backtrack summ and skip coin i
            summ -= coins[i]
            skip = dfs(i + 1, summ)
            
            # 3. Pick the best valid result using elif/else
            if take == -1:
                res = skip
            elif skip == -1:
                res = take
            else:
                res = min(take, skip)
                
            mem[(i, summ)] = res 
            return res
            
        return dfs(0, 0)
