import math
import heapq


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def euclidean_distance(x, y):
            return math.sqrt(x**2 + y**2)

        # Create a max heap
        heap = []
        for x, y in points:
            dist = euclidean_distance(x, y)
            heapq.heappush(heap, (-dist, x, y))
            if len(heap) > k:
                heapq.heappop(heap)

        # now our heap only have k elements which are closest
        return [(x, y) for _, x, y in heap]
