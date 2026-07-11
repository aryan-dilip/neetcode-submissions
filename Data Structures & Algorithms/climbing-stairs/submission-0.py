class Solution:
    def __init__(self):
        self.cache = {}

    def climbStairs(self, n: int) -> int:
        # base
        if n <= 2:
            return n
        
        if n in self.cache:
            return self.cache[n]

        retval = self.climbStairs(n - 1) + self.climbStairs(n - 2)
        self.cache[n] = retval

        return retval