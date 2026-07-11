class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if not nums:
            return [-1, -1]

        component_sum = {} # Stores {remaining_sum: index}

        for i, val in enumerate(nums):
            if val in component_sum:
                return [component_sum[val], i]
            component_sum[target - val] = i

        return [-1, -1]
        