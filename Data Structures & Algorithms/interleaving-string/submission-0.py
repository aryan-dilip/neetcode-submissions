class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        N, M, Z = len(s1), len(s2), len(s3)
        if N + M != Z:
            return False

        dp = [False] * (M + 1)
        next_dp = [False] * (M + 1)
        dp[0] = True
        for j in range(1, M + 1):
            dp[j] = s2[:j] == s3[:j]

        for i in range(1, N + 1):
            ch1 = s1[i - 1]
            dp[0] = dp[0] and ch1 == s3[i - 1]
            for j in range(1, M + 1):
                ch2 = s2[j - 1]
                ch3 = s3[i + j - 1]
                
                if ch1 != ch3 and ch2 != ch3:
                    dp[j] = False
                    continue 
                
                from_ch1 = (ch1 == ch3) and dp[j]
                from_ch2 = (ch2 == ch3) and dp[j - 1]
                dp[j] = from_ch1 or from_ch2

        return dp[M]

    
    
    # def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
    #     N, M, Z = len(s1), len(s2), len(s3)
    #     if N + M != Z:
    #         return False

    #     @cache
    #     def dfs(i, j):
    #         if i == N and j == M:
    #             return True

    #         res = False
    #         if i < N and s1[i] == s3[i + j]:
    #             res = res or dfs(i + 1, j)
    #         if j < M and s2[j] == s3[i + j]:
    #             res = res or dfs(i, j + 1)

    #         return res
        
    #     return dfs(0, 0)