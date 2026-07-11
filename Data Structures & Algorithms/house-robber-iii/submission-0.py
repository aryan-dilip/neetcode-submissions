# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node) -> tuple[int, int]:
            """ 
            Maximum money robber can rob by including the node vs without including the node

            Returns:
                tuple[int, int]: [withRoot, withoutRoot]
            """
            if not node:
                return [0, 0]
            
            left_with, left_without = dfs(node.left)
            right_with, right_without = dfs(node.right)

            max_with = node.val + left_without + right_without
            max_without = (
                max(left_with, left_without) + 
                max(right_with, right_without)
            )

            return [max_with, max_without]

        return max(dfs(root))



