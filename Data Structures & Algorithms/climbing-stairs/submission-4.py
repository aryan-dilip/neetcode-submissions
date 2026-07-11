class Solution:
    def climbStairs(self, n: int) -> int:
        # base case
        if n <= 2:
            return n

        dp = [1, 2]
        k = 3
        # n = 4
        while k <= n: # 3 -> [2, 3] | 4 -> [3, 5]
            tmp = dp[1]
            dp[1] = dp[1] + dp[0]
            dp[0] = tmp
            k += 1

        return dp[1]
