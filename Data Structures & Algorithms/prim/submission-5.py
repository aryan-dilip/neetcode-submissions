class Solution:
    def minimumSpanningTree(self, n: int, edges: list[list[int]]) -> int:
        """
        Computes the minimum spanning tree for an undirected graph.
        Utilizes prim's algorithm to create the minimum spanning tree
        and then return the total weight of the tree

        Args:
            n (int): number of vertices in the graph
            edges (list[list[int]]): edges going from src -> dest with weight (src, dst, weight)

        Returns:
            int: total weight of the mst

        Time Complexity: O(E*log(E)) or O(E*log(V))
        Space Complexity: O(E + V) due to adjacency list or O(E) since E <= V^2
        """

        # Create an adjacency list
        # since the graph is undirected we need to store srt -> dst and dst -> src
        adj = collections.defaultdict(list)
        for source, destination, weight in edges:
            adj[source].append((destination, weight))
            adj[destination].append((source, weight))

        # create a min heap to store the cost to the path
        # min_heap: [(cost, src, dst)]
        min_heap = []
        visit = set()  # just contains the vertex we visited
        mst_weight = 0

        # add a random node, let's add 0
        for destination, weight in adj[0]:
            heapq.heappush(min_heap, (weight, 0, destination))
        visit.add(0)

        while min_heap and len(visit) < n:
            weight, source, destination = heapq.heappop(min_heap)
            if destination in visit:
                continue
            visit.add(destination)
            mst_weight += weight

            # add the neighbors of destination to the heap
            for neighbor, nei_weight in adj[destination]:
                if neighbor in visit:
                    continue
                heapq.heappush(min_heap, (nei_weight, destination, neighbor))

        if len(visit) != n:
            return -1

        return mst_weight


 