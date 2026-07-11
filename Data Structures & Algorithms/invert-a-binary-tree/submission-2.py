# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # TC: O(n) SC: O(n)
        if not root:
            return None

        # we have the parent node which is root
        # try to switch the order or its child

        curr_left, curr_right = root.left, root.right
        root.left = self.invertTree(curr_right)
        root.right = self.invertTree(curr_left)

        return root
        