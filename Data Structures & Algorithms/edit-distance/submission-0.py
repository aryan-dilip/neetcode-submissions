import math


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        inf = math.inf
        N, M = len(word1), len(word2)

        dp = [0] * (M + 1)
        for j in range(M + 1):
            dp[j] = j

        for i in range(1, N + 1):
            ch1 = word1[i - 1]
            next_dp = [inf] * (M + 1)
            next_dp[0] = i
            for j in range(1, M + 1):
                ch2 = word2[j - 1]

                if ch1 == ch2:
                    next_dp[j] = dp[j - 1]
                else:
                    next_dp[j] = 1 + min(
                        next_dp[j - 1], # insert
                        dp[j], # delete
                        dp[j - 1] # replace
                    )
            dp = next_dp
        return dp[M]
