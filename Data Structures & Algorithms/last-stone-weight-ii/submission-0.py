class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones)
        target = total // 2
        N = len(stones)

        # (i, s) max sum <= s we can reach with i values
        dp = [0] * (target + 1)
        for w in stones:
            for s in range(target, w - 1, -1):
                dp[s] = max(
                    dp[s], # skip
                    dp[s - w] + w # include
                )
        
        best_half = dp[target]
        return abs(best_half * 2 - total)
    
    # def lastStoneWeightII(self, stones: List[int]) -> int:
    #     total = sum(stones)
    #     target = total // 2
    #     N = len(stones)

    #     # (i, s) max sum <= s we can reach with i values
    #     dp = [[0] * (target + 1) for _ in range(N + 1)]

    #     for i in range(1, N + 1):
    #         for s in range(1, target + 1):
    #             if stones[i - 1] <= s:
    #                 # include
    #                 dp[i][s] = max(
    #                     dp[i - 1][s - stones[i - 1]] + stones[i - 1],
    #                     dp[i - 1][s]
    #                 )
    #             else:
    #                 # skip
    #                 dp[i][s] = dp[i - 1][s]
        
    #     best_half = dp[N][target]
    #     return abs(best_half * 2 - total)