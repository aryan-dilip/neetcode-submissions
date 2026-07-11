class Solution:
    def climbStairs(self, n: int) -> int:
        # base case
        if n <= 2:
            return n

        cache = [0] * (n + 1)
        cache[1] = 1
        cache[2] = 2

        def memoization(n: int):
            if cache[n]:
                return cache[n]
            
            cache[n] = memoization(n - 1) + memoization(n - 2)
            return cache[n]

        return memoization(n)
