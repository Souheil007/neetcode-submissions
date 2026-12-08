class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d= {}
        for i in strs : 
            sorted_text = "".join(sorted(i)) 
            if sorted_text not in d:
                d[sorted_text] = []
            d[sorted_text].append(i)
        return list(d.values())

        