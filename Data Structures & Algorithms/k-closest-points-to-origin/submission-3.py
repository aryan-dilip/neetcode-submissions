import math
import heapq


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def euclidean_distance(x, y):
            return math.sqrt(x**2 + y**2)

        distance = []
        for x, y in points:
            distance.append((euclidean_distance(x, y), (x, y)))

        heapq.heapify(distance) # O(n) apparently

        retval = []
        while k > 0:
            _, point = heapq.heappop(distance)
            retval.append(point)
            k -= 1

        return retval


        