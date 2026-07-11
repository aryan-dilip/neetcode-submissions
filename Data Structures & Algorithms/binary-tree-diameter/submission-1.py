# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Time Complexity: O(n)
        # Space Complexity: O(log(n)) -> worst case O(n)
        max_dia = 0

        def max_height(node: TreeNode | None) -> int:
            """ Returns max_height for a tree """
            nonlocal max_dia

            if not node:
                return 0

            left_height = 0
            if node.left:
                left_height = 1 + max_height(node.left)

            right_height = 0
            if node.right:
                right_height = 1 + max_height(node.right)

            max_dia = max(max_dia, left_height + right_height)

            return max(left_height, right_height)

        max_height(root)
        return max_dia

            