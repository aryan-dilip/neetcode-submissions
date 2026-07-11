class Graph:
    def __init__(self):
        self.adj_list = {}

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adj_list:
            self.adj_list[src] = []
        if dst not in self.adj_list:
            self.adj_list[dst] = []
        self.adj_list[src].append(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adj_list or dst not in self.adj_list:
            return False
        edge_index = -1
        for i in range(len(self.adj_list[src])):
            if self.adj_list[src][i] == dst:
                edge_index = i
                break

        if edge_index == -1:
            return False

        self.adj_list[src].pop(edge_index)
        return True

    def hasPath(self, src: int, dst: int) -> bool:
        # This can be achieved using DFS where try to go to 
        # all edges from src -> dst and if we find a path we return true 
        # otherwise we return false
        visit = set()

        def dfs(src: int, dst: int, visit: Set[int]) -> bool:
            if src not in self.adj_list or dst not in self.adj_list:
                return False
            if src == dst:
                return True
            visit.add(src)
            for edge in self.adj_list[src]:
                if dfs(edge, dst, visit):
                    return True
            visit.remove(src)
            return False

        return dfs(src, dst, visit)
