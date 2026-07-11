import heapq
from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time Complexity: O(n + n * log(n) + k * log(k)) -> O(nlog(n))
        # Space Complexity: O(n + n + k) -> O(n + k)
        counts = Counter(nums)
        min_heap = []

        for num, count in counts.items():
            heapq.heappush(min_heap, (-count, num))

        res = []
        while min_heap and k > 0:
            res.append(heapq.heappop(min_heap)[1])
            k -= 1

        return res
