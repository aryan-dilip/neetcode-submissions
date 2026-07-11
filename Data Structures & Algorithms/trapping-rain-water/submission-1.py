import unittest
from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_left, max_right = height[0], height[-1]
        res = 0
        while left < right:
            if max_left < max_right:
                if max_left - height[left] >= 0:
                    res += max_left - height[left]
                left += 1
                max_left = max(max_left, height[left])
            else:
                if max_right - height[right] >= 0:
                    res += max_right - height[right]
                right -= 1
                max_right = max(max_right, height[right])

        return res


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual(9, s.trap([0, 2, 0, 3, 1, 0, 1, 3, 2, 1]))
