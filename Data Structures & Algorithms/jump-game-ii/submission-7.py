class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums) == 1 :
            return 0
        
        op=1
        maxjump = nums[0]-1
        steps = nums[0]-1
        for i in range(1,len(nums)-1) :
            x = nums[i]
            if x >maxjump: 
                maxjump = x 
                 
            if steps == 0:
                steps = maxjump
                op+=1
            maxjump-=1
            steps-=1
        return op
        