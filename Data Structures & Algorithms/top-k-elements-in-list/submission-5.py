import heapq
from collections import Counter
from typing import List


class Solution:
    # Using Frequency Map (Bucket Sort)
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time Complexity: O(n)
        # Space Complexity: O(n)
        N = len(nums)
        counts = Counter(nums)
        freq = [[] for _ in range(N + 1)]

        for num, cnt in counts.items():
            freq[cnt].append(num)

        res = []
        for i in range(len(freq) - 1, -1, -1):
            if k <= 0:
                break

            if not freq[i]:
                continue

            if len(freq[i]) < k:
                res.extend(freq[i])
                k -= len(freq[i])
            else:
                res.extend(freq[i][:k])
                k = 0

        return res

    # # Using Counter and min_heap
    # def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #     # Time Complexity: O(n + n * log(n) + k * log(k)) -> O(nlog(n))
    #     # Space Complexity: O(n + n + k) -> O(n + k)
    #     counts = Counter(nums)
    #     min_heap = []
    #
    #     for num, count in counts.items():
    #         heapq.heappush(min_heap, (-count, num))
    #
    #     res = []
    #     while min_heap and k > 0:
    #         res.append(heapq.heappop(min_heap)[1])
    #         k -= 1
    #
    #     return res