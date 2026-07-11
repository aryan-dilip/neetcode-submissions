import unittest
from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n

        for i in range(1, n):
            res[i] = res[i - 1] * nums[i - 1]

        suffix = 1
        for i in range(n - 2, -1, -1):
            res[i] = res[i] *  suffix * nums[i + 1]
            suffix *= nums[i + 1]

        return res


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual([48, 24, 12, 8], s.productExceptSelf([1, 2, 4, 6]))
        self.assertEqual([0, -6, 0, 0, 0], s.productExceptSelf([-1, 0, 1, 2, 3]))


