class Solution:
    def findMin(self, nums: List[int]) -> int:
        return self.research(nums,0,len(nums)-1)



    def research (self, nums: List[int] , l,r :int)-> int:
        mid = l + (r - l) // 2
        if r-l <=1 :
            return min(nums[l],nums[r])
        if nums[l]<nums[r]:
            return nums[l]
        elif nums[l]>nums[r] and nums[mid]<nums[r]:
            return (self.research(nums,l,mid))
        else : 
            return (self.research(nums,mid,r))


