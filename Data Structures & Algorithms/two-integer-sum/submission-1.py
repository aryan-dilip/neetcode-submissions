class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        component_sum = {}

        for i, num in enumerate(nums):
            if num in component_sum:
                return [component_sum[num], i]
            component_sum[target - num] = i

        return [-1, -1]