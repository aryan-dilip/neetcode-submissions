from collections import defaultdict


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Build adjacency list
        adj = defaultdict(list)
        for v1, v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)

        visit = set() # stores the vertexes we've already visited

        def connect(vertex: int):
            # visiting the current vertex
            visit.add(vertex)

            # now visit the neighbors of this vertex
            for neighbor in adj[vertex]:
                if neighbor not in visit:
                    connect(neighbor)

        # iterate through each vertex and try to check the number of connected components
        connected_components = 0
        for vertex in range(n):
            if vertex not in visit:
                connect(vertex)
                connected_components += 1

        return connected_components
