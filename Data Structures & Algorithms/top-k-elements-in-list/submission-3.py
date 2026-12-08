class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for i in nums:
            if i not in d :
                d[i]=0
            d[i]+=1
        by_val_desc = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))        
        i=0
        L= []
        for e in by_val_desc:  
            if i==k : 
                break
            L.append(e)
            i+=1
        return L