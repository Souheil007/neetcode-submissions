class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)<=1 : 
            return len(nums)
        sortedlist = sorted(nums)
        k=0
        temp =0
        for i in range(1,len(sortedlist)) : 
            if sortedlist[i]-sortedlist[i-1] == 1 :
                temp+=1
            elif sortedlist[i]-sortedlist[i-1] == 0 :
                continue
            else :
                temp=0
            if temp>k : 
                k=temp
        return k+1

        