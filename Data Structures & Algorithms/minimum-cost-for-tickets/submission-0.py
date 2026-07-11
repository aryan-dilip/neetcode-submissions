class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        N = len(days)
        cache = [float("inf")] * (N + 1)
        cache[-1] = 0

        for i in range(N - 1, -1, -1):
            min_cost = float("inf")
            for cost, duration in zip(costs, [1, 7, 30]):
                j = i
                while j < N and days[j] < days[i] + duration:
                    j += 1
                min_cost = min(min_cost, cost + cache[j])
            cache[i] = min_cost
        
        return cache[0]


