class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # TC: O(N * capacity) SC: O(capacity)
        N = len(profit)

        cache = [0] * (capacity + 1)

        # preprocess the first stage i == 0
        for cap in range(1, capacity + 1):
            if weight[0] <= cap:
                cache[cap] = (cap // weight[0]) * profit[0]
            
        for i in range(1, N):
            for cap in range(1, capacity + 1):
                if weight[i] <= cap:
                    cache[cap] = max(
                        cache[cap], # skip
                        profit[i] + cache[cap - weight[i]] # include
                    )
                else:
                    cache[cap] = cache[cap]
        
        return cache[capacity]



