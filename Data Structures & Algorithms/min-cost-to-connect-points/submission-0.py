import collections
import heapq


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)

        # We can consider the distance between two points as the weights
        # and we can assume that all points are connected
        # let's create an adjacency list using that approach
        adj = collections.defaultdict(list)
        for i in range(N):
            for j in range(N):
                if i == j:
                    continue
                
                v1 = points[i]
                v2 = points[j]
                cost = abs(v1[0] - v2[0]) + abs(v1[1] - v2[1])
                adj[(v1[0], v1[1])].append((v2[0], v2[1], cost))
                adj[(v2[0], v2[1])].append((v1[0], v1[1], cost))

        # our adjacency list store the following mapping src -> (dst, cost)

        # let's create a min heap that will store the following:
        # min_heap: [(cost to reach from src->dst, dst)]
        min_heap = []
        visit = set() # store the points visited (i, j)
        min_cost = 0

        # let's add points[0] to the min_heap
        for neighbor_i, neighbor_j, cost in adj[(points[0][0], points[0][1])]:
            heapq.heappush(min_heap, (cost, neighbor_i, neighbor_j))

        visit.add((points[0][0], points[0][1]))
        
        while min_heap and len(visit) != N:
            cost, curr_i, curr_j = heapq.heappop(min_heap)
            if (curr_i, curr_j) in visit:
                continue
            visit.add((curr_i, curr_j))
            min_cost += cost

            # add neighbors to the heap
            for neighbor_i, neighbor_j, neighbor_cost in adj[(curr_i, curr_j)]:
                if (neighbor_i, neighbor_j) in visit:
                    continue
                heapq.heappush(min_heap, (neighbor_cost, neighbor_i, neighbor_j))

        return min_cost
