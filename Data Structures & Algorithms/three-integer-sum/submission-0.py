from typing import List
import unittest


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []

        nums.sort()


        def two_sum(start, target):
            nonlocal res

            left, right = start, n - 1
            while left < right:
                sum = nums[left] + nums[right]

                if sum < target:
                    left += 1
                elif sum > target:
                    right -= 1
                else:
                    res.append([nums[start - 1], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < n - 1 and nums[left] == nums[left - 1]:
                        left += 1
                    while right > 1 and nums[right] == nums[right + 1]:
                        right -= 1


        i = 0
        while i < n - 2:
            two_sum(i + 1, -nums[i])
            i += 1
            while i < n - 2 and nums[i - 1] == nums[i]:
                i += 1

        return res


class test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual([[-1,-1,2],[-1,0,1]], s.threeSum([-1,0,1,2,-1,-4]))
        self.assertEqual([], s.threeSum([0, 1, 1]))
        self.assertEqual([[0, 0, 0]], s.threeSum([0, 0, 0]))
