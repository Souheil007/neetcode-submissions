class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        return self.research2d(matrix,0,len(matrix)-1,target)



    def research2d (self, matrix: List[List[int]], l,r,target :int)-> int:
        mid = l + (r - l) // 2
        if l > r : 
            return False
        
        if target > matrix[mid][-1] : 
            return (self.research2d(matrix,mid+1,r,target))
        elif target < matrix[mid][0] :
            return (self.research2d(matrix,l,mid-1,target))
        else: 
            return self.research(matrix[mid],0,len(matrix[mid]),target)

    def research (self, nums: List[int] , l,r,target :int)-> int:
        mid = l + (r - l) // 2
        if l > r : 
            return False
        if (target == nums[mid]) : 
            return True
        if target > nums[mid] : 
            return (self.research(nums,mid+1,r,target))
        else :
            return (self.research(nums,l,mid-1,target))