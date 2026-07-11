class UnionFind:
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.size = [1] * n
    
    def find(self, v1: int) -> int:
        """ Returns parent root """
        p1 = self.parent[v1]
        while p1 != self.parent[p1]:
            self.parent[p1] = self.parent[self.parent[p1]]
            p1 = self.parent[p1]
        return p1

    def union(self, v1: int, v2: int) -> bool:
        """ False if union is already there, True if union is done """
        p1, p2 = self.find(v1), self.find(v2)

        if p1 == p2:
            # Already connected! Cycle detected!
            return False

        if self.size[p1] < self.size[p2]:
            self.parent[p1] = p2
            self.size[p2] += self.size[p1]
        else:
            self.parent[p2] = p1
            self.size[p1] += self.size[p2]
        
        return True

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        uf = UnionFind(n)

        for v1, v2 in edges:
            if not uf.union(v1, v2):
                return False

        # check if there is no size in union find == n
        if max(uf.size) != n:
            return False

        return True

        