import math
from typing import List

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Objective: Give the k closest dps from origin (0,0)
        # We can utilize the min heap for this and remove the 
        # n-k smallest points to return the output
        # A good property of heapq is that we can store a tuple
        # where the first elem of the tuple is used for determining 
        # where to put the tuple in the heap
        min_heap = []
        for dp in points:
            x, y = dp
            eu_dist = self._euclidean_distance(x, y)
            min_heap.append((eu_dist, x, y))

        heapq.heapify(min_heap)
        retval = []
        while k > 0:
            _, x, y = heapq.heappop(min_heap)
            retval.append([x, y])
            k -= 1

        return retval

    def _euclidean_distance(self, x1: int, y1: int, x: int = 0, y: int = 0):
            # need to do sqrt((x1-x)^2 + (y1-y)^2)
            return math.sqrt((x1-x)**2 + (y1-y)**2)
