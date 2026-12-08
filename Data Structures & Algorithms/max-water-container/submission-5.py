class Solution:
    def maxArea(self, heights: List[int]) -> int:
        k = len(heights)-1
        i = 0
        area = ( k-i ) * min(heights[i],heights[k])
        while i<k :
            if heights[k]>heights[i] : 
                i+=1
            else :
                k-=1
            temparea = ( k-i ) * min(heights[i],heights[k])
            if temparea > area : 
                area = temparea
        return area
            

        