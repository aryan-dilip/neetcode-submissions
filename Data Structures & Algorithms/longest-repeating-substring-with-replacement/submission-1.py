class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        retval = 0
        l = 0
        maxf = 0

        for r in range(len(s)):
            counts[s[r]] = 1 + counts.get(s[r], 0)
            maxf = max(maxf, counts[s[r]])
            while (r - l + 1) - maxf > k:
                counts[s[l]] -= 1
                l += 1

            retval = max(retval, r - l  + 1)
        
        return retval
        