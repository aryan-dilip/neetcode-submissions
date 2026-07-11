class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        N = len(costs)
        dp = [0] * 3

        for c0, c1, c2 in costs:
            dp0 = c0 + min(dp[1], dp[2])
            dp1 = c1 + min(dp[0], dp[2])
            dp2 = c2 + min(dp[0], dp[1])

            dp = [dp0, dp1, dp2]

        return min(dp)

