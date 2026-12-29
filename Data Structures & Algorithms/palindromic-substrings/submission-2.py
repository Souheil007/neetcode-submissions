class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        def expand(l: int, r: int) -> str:
            count = 0
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
                count +=1
            return count
        count =0
        for i in range(n):
            
            count += expand(i, i)
            count += expand(i, i + 1)
            
        return count

        