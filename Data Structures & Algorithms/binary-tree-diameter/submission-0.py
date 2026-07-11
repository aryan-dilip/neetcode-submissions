# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        """
        Analysis:
            Time Complexity: O(n)
            Space Complexity: O(n) (average O(log(n))) 
        """
        diameter = 0

        def height(node: TreeNode | None) -> int:
            """ Returns the max height of the node """
            nonlocal diameter

            if not node:
                return 0

            left_height = height(node.left)
            right_height = height(node.right)

            if left_height + right_height > diameter:
                diameter = left_height + right_height
            
            return 1 + max(
                left_height, right_height
            )
        
        height(root)
        return diameter

