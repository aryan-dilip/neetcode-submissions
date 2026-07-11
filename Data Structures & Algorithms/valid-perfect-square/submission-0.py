class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left = 1
        right = num

        while left <= right:
            mid = (left + right) // 2
            mid_sqr = mid * mid
            if mid_sqr == num:
                return True
            elif mid_sqr > num:
                right = mid - 1
            else:
                left = mid + 1
        return False
        