class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])
        if min(ROWS, COLS) == 0:
            return 0
        dp = [0] * (COLS + 1)
        dp[-2] = 1
        for r in range(ROWS - 1, -1, -1):
            for c in range(COLS - 1, -1, -1):
                if obstacleGrid[r][c] == 1:
                    dp[c] = 0
                    continue

                dp[c] = dp[c] + dp[c + 1]

        return dp[0]
        """
        0 0 0
        0 0 1
        0 1 0
        """
