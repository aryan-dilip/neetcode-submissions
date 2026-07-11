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
        ps = []
        qs = []

        curr = p
        while curr:
            ps.append(curr)
            curr = curr.parent

        curr = q
        while curr:
            qs.append(curr)
            curr = curr.parent

        last_common = None
        while ps and qs and ps[-1] == qs[-1]:
            last_common = ps.pop()
            qs.pop()
        
        return last_common