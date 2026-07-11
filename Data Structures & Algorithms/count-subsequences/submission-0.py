class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        N, M = len(s), len(t)
        dp = [0] * (M + 1)
        dp[0] = 1

        for i in range(1, N + 1):
            sch = s[i - 1]
            prev = 1
            for j in range(1, M + 1):
                curr = dp[j]
                tch = t[j - 1]
                if sch == tch:
                    dp[j] = (
                        prev +
                        dp[j]
                    )
                else:
                    dp[j] = dp[j]
                prev = curr
            
            dp = dp
        
        return dp[M]
                    


    # def numDistinct(self, s: str, t: str) -> int:
    #     N, M = len(s), len(t)
    #     cache = {} # (i, j) -> num substring we can build with 0..i, 0..j

    #     def dfs(i: int, j: int) -> int:
    #         """ returns numer of ways to build sequence """
    #         if (i, j) in cache:
    #             return cache[(i, j)]

    #         # i -> s, j -> t
    #         if j == M:
    #             return 1
    #         elif i == N:
    #             return 0

    #         if s[i] == t[j]:
    #             cache[(i, j)] = (
    #                 dfs(i + 1, j + 1) + 
    #                 dfs(i + 1, j)
    #             )
    #         else:
    #             cache[(i, j)] = dfs(i + 1, j)
            
    #         return cache[(i, j)]
        
    #     return dfs(0, 0)