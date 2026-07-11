import collections


class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        # Create an adjacency list
        adj = collections.defaultdict(list)
        for src, dest in edges:
            adj[src].append(dest)

        visit = set()
        retval = []
        path = set()

        for node in range(n):
            # topological sort from node
            if not self.dfs(node, adj, visit, retval, path):
                return []

        retval.reverse()
        return retval

            
    def dfs(self, node: int, adj: dict[int, list[int]], visit: set[int], retval: list[int], path: set[int]):
        if node in path:
            # cycle detected
            return False
        if node in visit:
            return True
        
        path.add(node)

        # go through neighbors and recurively build the order
        for neighbor in adj[node]:
            if not self.dfs(neighbor, adj, visit, retval, path):
                return False
        
        # add to the reval
        visit.add(node)
        retval.append(node)
        path.remove(node)
        return True
