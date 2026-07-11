"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        if not p or not q:
            return None
        
        p_visit = set()
        node = p
        while node:
            p_visit.add(node)
            node = node.parent
        
        while q:
            if q in p_visit:
                return q
            q = q.parent

        
        return None
