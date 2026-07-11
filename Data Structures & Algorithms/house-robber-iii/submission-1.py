# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node: TreeNode | None) -> tuple[int, int]: 
            """
            Returns:
                [max money with root, max money without root]
            """

            if not node:
                return [0, 0]

            max_left = dfs(node.left)
            max_right = dfs(node.right)

            max_with_root = node.val + max_left[1] + max_right[1]
            max_without_root = max(max_left) + max(max_right)

            return [max_with_root, max_without_root]

        return max(dfs(root))
