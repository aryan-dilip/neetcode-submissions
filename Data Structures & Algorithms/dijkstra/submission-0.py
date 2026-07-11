import heapq


class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        # build adjacency list
        adj = collections.defaultdict(list) # maps src -> (dst, wt)
        for s, d, wt in edges:
            adj[s].append((d, wt))

        min_heap = [(0, src)] # Stores cost to vertex -> vertex
        shortest = {} # maps vertex -> min cost to reach vertex from src
        while min_heap:
            cost, vertex = heapq.heappop(min_heap)
            if vertex in shortest:
                continue
            shortest[vertex] = cost

            for d, wt in adj[vertex]:
                if d in shortest:
                    continue
                heapq.heappush(min_heap, (cost + wt, d))

        # handle unvisited vertex
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest