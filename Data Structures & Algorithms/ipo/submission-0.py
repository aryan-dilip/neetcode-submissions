class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        max_profits = [] # maximum profits customers can get (max_heap)
        min_capital = [(c, p) for c, p in zip(capital, profits)] # min_heap to determine what projects we can take
        heapq.heapify(min_capital)

        for i in range(k):
            while min_capital and min_capital[0][0] <= w:
                c, p = heapq.heappop(min_capital)
                heapq.heappush(max_profits, -p)
            
            if not max_profits:
                break

            w += -heapq.heappop(max_profits)

        return w

# T: O(klog(n))
# S: O(n)
