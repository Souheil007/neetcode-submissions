class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxjump = 0
        for i in range(0,len(nums)-1):
            if nums[i]>maxjump : 
                maxjump=nums[i]
            if maxjump ==0 :
                return False
            maxjump -=1
        return True
        
        