import math


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if not word1:
            return len(word2)
        if not word2:
            return len(word1)

        inf = math.inf

        if len(word2) > len(word1):
            word1, word2 = word2, word1

        N, M = len(word1), len(word2)
        dp = [0] * (M + 1)

        # preprocess
        dp[0] = 0
        for j in range(1, M + 1):
            dp[j] = j

        for i in range(1, N + 1):
            next_dp = [0] * (M + 1)
            next_dp[0] = i

            ch1 = word1[i - 1]
            for j in range(1, M + 1):
                ch2 = word2[j - 1]

                if ch1 == ch2:
                    next_dp[j] = dp[j - 1]
                else:
                    next_dp[j] = 1 + min(
                        dp[j],
                        next_dp[j - 1],
                        dp[j - 1]
                    )

            dp = next_dp
        return dp[M]


