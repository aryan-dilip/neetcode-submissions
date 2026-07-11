# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        return self.backtrack(root, targetSum, 0)
        
    def backtrack(self, root, target_sum, node_sum):
        if not root:
            return False
        
        node_sum += root.val

        if not root.left and not root.right:
            return node_sum == target_sum
        
        if self.backtrack(root.left, target_sum, node_sum):
            return True
        
        if self.backtrack(root.right, target_sum, node_sum):
            return True

        return False