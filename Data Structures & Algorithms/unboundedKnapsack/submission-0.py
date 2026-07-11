class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        N = len(profit)

        cache = {}

        def dfs(i, cap):
            if (i, cap) in cache:
                return cache[(i, cap)]
            if i == N:
                return 0
            
            if cap < 0:
                return 0
                
            if weight[i] <= cap:
                cache[(i, cap)] =  max(
                    dfs(i + 1, cap), # skip
                    profit[i] + dfs(i, cap - weight[i]) # include
                )
            else:
                cache[(i, cap)] = dfs(i + 1, cap)
            
            return cache[(i, cap)]
        
        return dfs(0, capacity)



