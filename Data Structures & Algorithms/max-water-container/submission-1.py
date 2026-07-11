from typing import List
import unittest


class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        left, right = 0, len(heights) - 1

        while left < right:
            area = min(heights[left], heights[right]) * (right - left)
            res = max(res, area)

            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1

        return res


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual(36, s.maxArea([1,7,2,5,4,7,3,6]))
        self.assertEqual(4, s.maxArea([2, 2, 2]))
        
