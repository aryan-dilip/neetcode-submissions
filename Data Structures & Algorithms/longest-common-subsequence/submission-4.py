class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        N1, N2 = len(text1), len(text2)
        if N1 < N2:
            text1, text2 = text2, text1
            N1, N2 = N2, N1
        
        
        prev = [0] * (N2 + 1)
        curr = [0] * (N2 + 1)

        for i in range(N1 - 1, -1, -1):
            for j in range(N2 - 1, -1, -1):
                if text1[i] == text2[j]:
                    curr[j] = 1 + prev[j + 1]
                else:
                    curr[j] = max(curr[j + 1], prev[j])
                
            prev, curr = curr, prev

        return prev[0]



    # def longestCommonSubsequence(self, text1: str, text2: str) -> int: # Memo
    #     N1, N2 = len(text1), len(text2)
    #     if min(N1, N2) == 0:
    #         return 0
        
    #     cache = {}

    #     def lcs(i1: int, i2: int) -> int:
    #         if i1 >= N1 or i2 >= N2:
    #             return 0
    #         if (i1, i2) in cache:
    #             return cache[(i1, i2)]

    #         c1, c2 = text1[i1], text2[i2]

    #         if c1 == c2:
    #             return 1 + lcs(i1 + 1, i2 + 1)
            
    #         cache[(i1, i2)] = max(lcs(i1 + 1, i2), lcs(i1, i2 + 1))
    #         return cache[(i1, i2)]

    #     return lcs(0, 0)
