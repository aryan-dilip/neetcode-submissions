import heapq


class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        # build adjacency list
        # need to add src -> dst and dst -> src as it is bidirectional
        adj = collections.defaultdict(list)
        for i in range(len(edges)):
            v1, v2 = edges[i]
            probability = succProb[i]
            adj[v1].append((v2, probability))
            adj[v2].append((v1, probability))

        max_heap = [(-1, start_node)] # stores success probability for the vertex, vertex
        visit = {} # maps node -> probability to reach that node from start
        while max_heap:
            negprob, vertex = heapq.heappop(max_heap)
            if vertex in visit:
                continue
            prob = -1 * negprob
            visit[vertex] = prob

            # early exit since we reached the end node
            if vertex == end_node:
                return prob

            # iterate through neighbors
            for d, p in adj[vertex]:
                if d in visit:
                    continue
                heapq.heappush(max_heap, (-1 * (prob * p), d))

        return 0

"""
Time Complexity: O(E*log(E)) -> O(E*log(V))
Space Complexity: O(E + V) -> Storing E edges for V vertices in the adj list
"""