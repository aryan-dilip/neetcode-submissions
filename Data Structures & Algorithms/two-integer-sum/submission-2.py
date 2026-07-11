from typing import List
import unittest


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) < 2:
            return [-1, -1]

        components = {}
        for i, num in enumerate(nums):
            if num in components:
                return [components[num], i]

            components[target - num] = i

        return [-1, -1]


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()
        self.assertEqual([0, 1], s.twoSum([3, 4, 5, 6], 7))
        self.assertEqual([0, 2], s.twoSum([4, 5, 6], 10))
        self.assertEqual([0, 1], s.twoSum([5, 5], 10))
    
    def test_negative(self):
        s = Solution()
        self.assertEqual([-1, -1], s.twoSum([1], 3))
        self.assertEqual([-1, -1], s.twoSum([1, 2, 3], 7))