class UnionFind:
    def __init__(self, n: int):
        """n is the number of vertex"""
        self.par = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, v: int) -> int:
        """Find the parent root for the vertex v"""
        p1 = self.par[v]
        while p1 != self.par[p1]:
            self.par[p1] = self.par[self.par[p1]] # Path compression
            p1 = self.par[p1]
        return p1

    def union(self, v1: int, v2: int) -> bool:
        """Connect two disjoint sets. Returns False if already connected"""
        p1, p2 = self.find(v1), self.find(v2)

        if p1 == p2:
            # already connected
            return False

        if self.rank[p1] <= self.rank[p2]:
            # make p2 the parent of p1
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        else:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]

        return True


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)

        connected_components = n
        for v1, v2 in edges:
            if uf.union(v1, v2):
                connected_components -= 1

        return connected_components
        