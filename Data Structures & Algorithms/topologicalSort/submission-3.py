import collections


class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        # Build adjacency list
        adj = collections.defaultdict(list)
        for src, dest in edges:
            adj[src].append(dest)

        res = []
        visited = set()
        path = set()

        def dfs(node: int) -> bool:
            """
            Tries to build the topological sort in reverse
            Returns:
                True if no cycles detected
                False if cycle detected
            """
            if node in path:
                return False
            elif node in visited:
                return True

            path.add(node)

            # go through neighbors
            for neighbor in adj[node]:
                if not dfs(neighbor):
                    return False

            path.remove(node)
            visited.add(node)
            res.append(node)

            return True

        for i in range(n):
            if not dfs(i):
                return []
        
        res.reverse()
        return res