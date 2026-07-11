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
        node = p
        p_chain = []
        while node:
            p_chain.append(node)
            node = node.parent
        
        q_chain = []
        node = q
        while node:
            q_chain.append(node)
            node = node.parent
        
        prev = None
        while p_chain and q_chain:
            if p_chain[-1] != q_chain[-1]:
                break
            prev = p_chain.pop()
            q_chain.pop()

        return prev




