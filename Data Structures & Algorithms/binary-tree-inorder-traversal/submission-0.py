# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        retval = []
        self._traverse(root, retval)
        return retval

    def _traverse(self, root, lst):
        if not root:
            return

        self._traverse(root.left, lst)
        lst.append(root.val)
        self._traverse(root.right, lst)