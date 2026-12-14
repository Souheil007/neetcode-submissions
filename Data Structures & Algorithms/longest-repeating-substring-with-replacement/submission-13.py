class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 1:
            return 1
            
        maxk = k
        maxlen = 0
        
        # Fix 1: Try every unique character in s as the target
        for target in set(s):
            i = 0
            j = 0
            k = maxk
            
            while j < len(s):
                # If it matches target, expand j
                if s[j] == target:
                    j += 1
                    maxlen = max(maxlen, j - i)
                # If it doesn't match, spend a replacement if we have one
                elif k > 0:
                    k -= 1
                    j += 1
                    maxlen = max(maxlen, j - i)
                # Fix 2: Out of replacements, so shrink from the left (i)
                else:
                    # If the character leaving the window wasn't target, refund k
                    if s[i] != target:
                        k += 1
                    i += 1
                    
        return maxlen
