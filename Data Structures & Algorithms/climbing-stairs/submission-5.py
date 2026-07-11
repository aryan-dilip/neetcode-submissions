class Solution:
    def climbStairs(self, n: int) -> int:
        # base case
        if n <= 2:
            return n

        dp = [1, 2]
        k = 3
        while k <= n:
            dp[1], dp[0] = dp[1] + dp[0], dp[1]
            k += 1
        return dp[1]
