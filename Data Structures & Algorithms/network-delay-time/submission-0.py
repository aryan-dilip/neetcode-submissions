class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # let's build an adjacency list to represent the graph
        adj = collections.defaultdict(list) # maps src -> (dst, time)
        for src, dst, time in times:
            adj[src].append((dst, time))

        # let's use min_heap to select the shortest cost from k -> a vertex
        min_heap = [(0, k)] # <time to vertex, vertex>
        shortest = {} # maps vertex -> min time from k -> vertex
        while min_heap:
            time, vertex = heapq.heappop(min_heap)
            if vertex in shortest:
                continue
            shortest[vertex] = time

            for dst, dt in adj[vertex]:
                if dst in shortest:
                    continue
                heapq.heappush(min_heap, (time + dt, dst))

        for i in range(1, n + 1):
            if i not in shortest:
                return -1

        return max(shortest.values())