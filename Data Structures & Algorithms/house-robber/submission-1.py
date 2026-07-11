class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = [-1] * len(nums)

        def rob_house(i: int):
            if i >= len(nums):
                return 0
            if cache[i] != -1:
                return cache[i]

            cache[i] =  max(nums[i] + rob_house(i + 2), rob_house(i + 1))
            return cache[i]

        return rob_house(0)