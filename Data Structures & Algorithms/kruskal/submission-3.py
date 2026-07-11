class UnionFind:
    def __init__(self, n: int):
        """n -> number of vertices"""
        self.par = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, v: int):
        """Returns the parent of the vertex v"""
        p1 = self.par[v]
        while p1 != self.par[p1]:
            self.par[p1] = self.par[self.par[p1]]  # making the tree small1
            p1 = self.par[p1]

        return p1

    def union(self, v1: int, v2: int):
        p1, p2 = self.find(v1), self.find(v2)

        if p1 == p2:
            return False

        if self.rank[p1] < self.rank[p2]:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        else:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]

        return True


class Solution:
    def minimumSpanningTree(self, n: int, edges: list[list[int]]) -> int:
        """
        Returns total weight of the missing spanning tree using Kruskal's Union Find
        Approach

        Args:
            n (int): Number of vertices in the graph
            edges (list[list[int]]): list of undirected edge (vertex1, vertex2, weight)

        Returns:
            int: Total weight of the minimum spanning tree
        """
        min_heap = []  # will be (weight, v1, v2)
        for v1, v2, weight in edges:
            heapq.heappush(min_heap, (weight, v1, v2))

        uf = UnionFind(n)
        mst_weight, components = 0, n
        while components > 1 and min_heap:
            weight, v1, v2 = heapq.heappop(min_heap)
            # try to union this
            if not uf.union(v1, v2):
                continue

            mst_weight += weight
            components -= 1

        return mst_weight if components == 1 else -1


