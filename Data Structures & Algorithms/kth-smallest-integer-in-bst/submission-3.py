# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        inorder = []

        def _inorder(root):
            if root is None:
                return

            _inorder(root.left)
            inorder.append(root.val)
            _inorder(root.right)

        _inorder(root)

        return inorder[k - 1]
    

        