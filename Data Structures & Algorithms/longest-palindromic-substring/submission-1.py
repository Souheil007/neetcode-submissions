class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best = ""

        def expand(l: int, r: int) -> str:
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return s[l + 1 : r]

        for i in range(n):
            odd = expand(i, i)
            even = expand(i, i + 1)
            
            if len(odd) > len(best):
                best = odd
            if len(even) > len(best):
                best = even

        return best
