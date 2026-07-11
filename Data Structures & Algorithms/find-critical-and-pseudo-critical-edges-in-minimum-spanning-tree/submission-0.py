class UnionFind:
    def __init__(self, n: int):
        """n is the number of vertices"""
        self.parent = [i for i in range(n)]
        self.size = [1] * n

    def find(self, v1: int) -> int:
        """Find the root of v1"""
        p1 = self.parent[v1]
        while p1 != self.parent[p1]:
            self.parent[p1] = self.parent[self.parent[p1]]
            p1 = self.parent[p1]
        return p1

    def union(self, v1: int, v2: int) -> bool:
        """Try to connect two trees, False if already connected else True"""
        p1, p2 = self.find(v1), self.find(v2)

        if p1 == p2:
            # connected
            return False
        
        if self.size[p1] < self.size[p2]:
            self.parent[p1] = p2
            self.size[p2] += self.size[p1]
        else:
            self.parent[p2] = p1
            self.size[p1] += self.size[p2]

        return True


class Solution:
    def mst_weight(self, n: int, edges: list[list[int]], ignore_vertex=-1, force_add_vertex: list[int] | None = None):
        """Returns the mst weight for the provided sorted edges"""
        # create a union find
        uf = UnionFind(n)

        # Go through each edge and try to connect it
        connected, mst_weight = n, 0
        if force_add_vertex:
            v1, v2, weight, _ = force_add_vertex
            uf.union(v1, v2)
            connected -= 1
            mst_weight += weight

        for v1, v2, weight, i in edges:
            if ignore_vertex == i:
                continue
            if connected == 1:
                break
            if not uf.union(v1, v2):
                continue
            mst_weight += weight
            connected -= 1
        
        return mst_weight if connected == 1 else -1


    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        """n -> number of vertex, each edge is: [v1, v2 weight]"""
        N = len(edges)
        # add the index of each edge to the edge
        for i in range(N):
            edges[i].append(i)
        # sort the edge based on the weight
        edges.sort(key=lambda e: e[2])
        
        # Figure out what is the weight for an mst
        mst_weight = self.mst_weight(n, edges)
        if mst_weight == -1:
            return [[], []]

        # Determine critical and pseudo critical edges
        critical, pseudocritical = [], []
        for v1, v2, weight, i in edges:
            # 1) Check for critical edge
            # 1.1) Remove the current edge
            new_mst_weight = self.mst_weight(n, edges, ignore_vertex=i)
            # 1.2) if weight increased, add to critical and continue the loop
            if new_mst_weight == -1 or new_mst_weight > mst_weight:
                critical.append(i)
                continue

            # 2) Check for non critical edge
            # 2.1) Force add this edge
            new_mst_weight = self.mst_weight(n, edges, force_add_vertex=(v1, v2, weight, i))
            # 2.2) if the weight is same, add to pseudo critical 
            if new_mst_weight == mst_weight:
                pseudocritical.append(i)

        return [critical, pseudocritical]

            
