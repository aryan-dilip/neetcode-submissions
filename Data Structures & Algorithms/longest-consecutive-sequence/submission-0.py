import unittest
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        items = set(nums)
        max_consecutive = 0

        for elem in items:
            if elem - 1 in items:
                continue
            
            start = elem
            count = 0
            while start in items:
                start += 1
                count += 1

            max_consecutive = max(max_consecutive, count)

        return max_consecutive


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual(4, s.longestConsecutive([2, 20, 4, 10, 3, 4, 5]))
        self.assertEqual(7, s.longestConsecutive([0, 3, 2, 5, 4, 6, 1, 1]))

