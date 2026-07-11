class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        N = len(profit)

        cache = [[0] * (capacity + 1) for _ in range(N)]

        # preprocess the first stage i == 0
        for cap in range(1, capacity + 1):
            if weight[0] <= cap:
                cache[0][cap] = (cap // weight[0]) * profit[0]
            
        for i in range(1, N):
            for cap in range(1, capacity + 1):
                if weight[i] <= cap:
                    cache[i][cap] = max(
                        cache[i - 1][cap], # skip
                        profit[i] + cache[i][cap - weight[i]] # include
                    )
                else:
                    cache[i][cap] = cache[i - 1][cap]
        
        return cache[N - 1][capacity]



