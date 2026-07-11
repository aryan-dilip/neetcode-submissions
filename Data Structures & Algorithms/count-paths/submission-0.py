class Solution:
  def uniquePaths(self, m: int, n: int) -> int:
    if min(m, n) == 0:
      return 0
    dp = [0] * n
    dp[-1] = 1
    # all we need to do is to set dp[-1] -> 1 
    # and then the rest will be computed accordingly
    for _ in range(m - 1, -1, -1):
      # compute the dp val for each elem in row
      for c in range(n - 2, -1, -1):
        dp[c] = dp[c] + dp[c + 1]
    return dp[0]
