"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        adj_list = {}
        adj_list[node] = Node(node.val)
        queue = deque([node])

        while queue:
            curr = queue.popleft()
            for neighbor in curr.neighbors:
                if neighbor not in adj_list:
                    adj_list[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                adj_list[curr].neighbors.append(adj_list[neighbor])
        return adj_list[node]
        