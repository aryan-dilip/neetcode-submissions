class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        N = len(nums)
        dp = collections.defaultdict(int)
        dp[0] = 1 # 1 way to reach sum of 0 with 0 elems

        for i in range(N):
            next_dp = collections.defaultdict(int)
            for curr_sum, ways in dp.items():
                next_dp[curr_sum + nums[i]] += ways
                next_dp[curr_sum - nums[i]] += ways
            dp = next_dp

        return dp[target]
