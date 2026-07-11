class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # create a subarray that is twice of nums
        N = len(nums)
        global_min = nums[0]
        global_max = nums[0]
        curr_min = 0
        curr_max = 0
        total = 0
        for n in nums:
            curr_min = min(n, curr_min + n)
            curr_max = max(n, curr_max + n)
            global_min = min(global_min, curr_min)
            global_max = max(global_max, curr_max)
            total += n
        if global_max < 0:
            return global_max
        return max(global_max, total - global_min)
