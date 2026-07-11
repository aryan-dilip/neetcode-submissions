import math
import heapq


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def euclidean_distance(x1, y1, x2 = 0, y2 = 0):
            return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

        min_heap = []
        for x, y in points:
            dist = euclidean_distance(x, y)
            heapq.heappush(min_heap, (dist, x, y))

        res = []
        while k > 0:
            _, x, y = heapq.heappop(min_heap)
            res.append([x, y])
            k -= 1

        return res