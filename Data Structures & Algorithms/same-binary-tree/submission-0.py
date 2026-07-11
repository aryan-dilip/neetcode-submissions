# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorder(self, node: Optional[TreeNode], res: list[TreeNode | None]) -> None:
        """ TC: O(n), SC: O(log(n)) """
        if not node:
            res.append(None)
            return

        res.append(node.val)
        self.inorder(node.left, res)
        self.inorder(node.right, res)

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        """ TC: O(n), SC: O(log(n)) """
        inorder_p, inorder_q = [], []
        self.inorder(p, inorder_p)
        self.inorder(q, inorder_q)

        return inorder_p == inorder_q