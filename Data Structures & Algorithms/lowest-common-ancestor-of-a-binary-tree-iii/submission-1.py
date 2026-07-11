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
        if p == q:
            return p
            
        ps = []
        qs = []

        # O(log(n))
        curr = p
        while curr:
            ps.append(curr)
            curr = curr.parent

        # O(log(n))
        curr = q
        while curr:
            qs.append(curr)
            curr = curr.parent

        # O(log(n))
        last_common = None
        while ps and qs and ps[-1] == qs[-1]:
            last_common = ps.pop()
            qs.pop()
        
        return last_common