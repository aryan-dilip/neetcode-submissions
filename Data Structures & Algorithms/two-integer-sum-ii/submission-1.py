from typing import List
import unittest


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            sum = numbers[left] + numbers[right]

            if sum < target:
                left += 1
            elif sum > target:
                right -= 1
            else:
                return [left + 1, right + 1]

        return [-1, -1]


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual([1, 2], s.twoSum([1, 2, 3, 4], 3))
        