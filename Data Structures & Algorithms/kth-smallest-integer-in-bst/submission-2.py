# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        processed = 0
        stack = []
        curr = root

        while curr or stack:
            # go to the left nodes
            while curr:
                stack.append(curr)
                curr = curr.left
            
            # process all left nodes
            # now process root and go to the right node
            curr = stack.pop()
            processed += 1
            if processed == k:
                return curr.val
            
            # go to the right node
            curr = curr.right

        return -1