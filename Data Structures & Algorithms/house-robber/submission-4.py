from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return -1
        if len(nums) == 1:
            return nums[0]

        rob1, rob2 = 0, 0
        for house in nums:
            tmp = max(rob1 + house, rob2)
            rob1 = rob2
            rob2 = tmp
        return rob2
