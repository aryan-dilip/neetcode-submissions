class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Bottom Up approach
        total = sum(nums)
        if total % 2 == 1:
            return False

        target = total // 2
        N = len(nums)

        # two dimensional cache, [i][t]
        # will represent if it is possible to reach a target t with only first i values
        cache = [False] * (target + 1)
        cache[0] = True # 0 sum can be achieved by using 0 items

        for num in nums:
            for t in range(target, num - 1, -1): # reverse order
                # t -> if we can reach this sum using i values
                cache[t] = (
                    cache[t] or # skip
                    cache[t - num]
                )
        
        return cache[target]

    # def canPartition(self, nums: List[int]) -> bool:
    #     # Bottom Up approach
    #     total = sum(nums)
    #     if total % 2 == 1:
    #         return False

    #     target = total // 2
    #     N = len(nums)

    #     # two dimensional cache, [i][t]
    #     # will represent if it is possible to reach a target t with only first i values
    #     cache = [[False] * (target + 1) for _ in range(N + 1)]

    #     for i in range(N + 1):
    #         cache[i][0] = True # as we can always reach 0 sum by not selecting anything

    #     for i in range(1, N + 1):
    #         num = nums[i - 1]
    #         for t in range(1, target + 1):
    #             # t -> if we can reach this sum using i values
    #             if num <= t:
    #                 cache[i][t] = (
    #                     cache[i - 1][t] or # skip
    #                     cache[i - 1][t - num]
    #                 )
    #             else:
    #                 cache[i][t] = cache[i - 1][t]
        
    #     return cache[N][target]



    # def canPartition(self, nums: List[int]) -> bool:
    #     # Brute Force Approach + memoization example
    #     total = sum(nums)
    #     if total % 2 == 1:
    #         return False

    #     target = total // 2

    #     cache = {} # (i, target) -> bool

    #     # Go through each index, decide if we want to pick nums[index] or skip it
    #     # @cache
    #     def dfs(i, target) -> bool:
    #         # base
    #         if i == len(nums) or target < 0:
    #             return False
    #         if (i, target) in cache:
    #             return cache[(i, target)]

    #         if target == 0:
    #             return True

    #         if nums[i] <= target:
    #             cache[(i, target)] = (
    #                 dfs(i + 1, target) or
    #                 dfs(i + 1, target - nums[i])
    #             )
    #         else:
    #             cache[(i, target)] = dfs(i + 1, target)
            
    #         return cache[(i, target)]
        
    #     return dfs(0, target)
