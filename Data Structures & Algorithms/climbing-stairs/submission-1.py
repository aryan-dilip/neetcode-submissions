class Solution:
    def climbStairs(self, n: int) -> int:
        # 3, 2, 1
        # 2  1
        # 4, 3, 2, 1
        # 2, 2, 1
        # if n == 1 -> only 1 way
        # if n == 2 -> two ways
        # n -> 3 (steps for n - 2) + (steps for n - 1)
        # base case
        if n <= 2:
            return n

        return self.climbStairs(n - 1) + self.climbStairs(n - 2)