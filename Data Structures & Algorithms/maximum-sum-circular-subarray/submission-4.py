class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        glob_max, glob_min = nums[0], nums[0]
        cur_max, cur_min = 0, 0
        total = 0

        for num in nums:
            total += num
            cur_max = max(cur_max + num, num)
            cur_min = min(cur_min + num, num)
            glob_max = max(glob_max, cur_max)
            glob_min = min(glob_min, cur_min)

        if glob_max < 0:
            # Edge Case
            return glob_max

        return max(glob_max, total - glob_min)