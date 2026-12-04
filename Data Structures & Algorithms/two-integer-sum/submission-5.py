class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i,j in enumerate(nums) :
            x = target - j
            if x in nums[i+1:]: 
                return [i,nums[i+1:].index(x)+i+1] 

        