class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.research(nums,0,len(nums)-1,target)
    def research (self, nums: List[int] , l,r,target :int)-> int:
        mid = l + (r - l) // 2
        if l > r : 
            return -1
        if (target == nums[mid]) : 
            return mid 
        if target > nums[mid] : 
            return (self.research(nums,mid+1,r,target))
        else :
            return (self.research(nums,l,mid-1,target))