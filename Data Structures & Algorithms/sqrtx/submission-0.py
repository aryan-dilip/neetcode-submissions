class Solution:
    def mySqrt(self, x: int) -> int:
        left = 1
        right = x
        res = 0

        while left <= right:
            mid = (left + right) // 2
            mid_sqr = mid * mid

            if mid_sqr == x:
                return mid
            elif mid_sqr > x:
                right = mid - 1
            else:
                left = mid + 1
                res = mid

        return res