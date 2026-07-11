# Definition for a binary tree root.
# class Treeroot:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root):
        """
        Analysis:
            Time Complexity: O(N)
            Space Complexity: O(N) -> due to recursive stack
        """
        if not root:
            return None

        # root -> root
        curr_left, curr_right = root.left, root.right
        root.left = None
        root.right = None
        if curr_left:
            root.right = self.invertTree(curr_left)
        if curr_right:
            root.left = self.invertTree(curr_right)
        
        return root
