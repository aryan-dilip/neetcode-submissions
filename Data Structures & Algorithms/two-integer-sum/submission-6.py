class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        N = len(nums)
        component_sum = {}

        for i in range(N):
            ch = nums[i]

            if ch in component_sum:
                return [component_sum[ch], i]

            component_sum[target - ch] = i

        return [-1, -1]
