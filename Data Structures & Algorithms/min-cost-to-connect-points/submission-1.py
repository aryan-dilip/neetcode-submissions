class UnionFind:
    def __init__(self, n: int):
        self.par = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, v1: int) -> int:
        """Finds the parent of the vertex v1"""
        p1 = self.par[v1]

        while p1 != self.par[p1]:
            self.par[p1] = self.par[self.par[p1]]
            p1 = self.par[p1]

        return p1

    def union(self, v1: int, v2: int) -> bool:
        """
        Connect v1 and v2. If already connected return False 
        else connect and return True
        """
        p1, p2 = self.find(v1), self.find(v2)

        if p1 == p2:
            # connected -> return false
            return False
        
        if self.rank[p1] < self.rank[p2]:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        else:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
            
        return True

class Solution:
    def manhattan_distance(self, p1: list[int], p2: list[int]) -> int:
        return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        min_heap = [] # stores (weight, v1, v2)
        # 1) go through each points and compute distance
        for i in range(N):
            for j in range(N):
                if i == j:
                    continue
                distance = self.manhattan_distance(points[i], points[j])
                # 2) throw that edge in a min heap
                heapq.heappush(min_heap, (distance, i, j))

        # 3) union the edges in order to form the mst
        uf = UnionFind(N)
        # 4) while the min_heap is not done or the connected components != 1
        components, mst_weight = N, 0
        while min_heap and components > 1:
            # 4.1) Get the edge with lowest weight
            distance, i, j = heapq.heappop(min_heap)
            # 4.2) Try to join this edge in the connected graph
            if not uf.union(i, j):
                continue

            # 4.3) update the components and mst_weight
            components -= 1
            mst_weight += distance

        # 6) return the total weight of the mst
        return mst_weight