import math 
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxi = neg_inf = -math.inf
        localm = 0
        for i in nums : 
            localm+= i
            if localm > maxi :
                maxi = localm
            if localm< 0 :
                localm = 0 
                continue
        return maxi