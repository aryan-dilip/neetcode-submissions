# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # could be done with inorder traversal
        # we keep an array
        arr = []
        self.inorder(root, arr)
        return arr[k - 1]

    def inorder(self, node, lst):
        if not node:
            return
        
        self.inorder(node.left, lst)
        lst.append(node.val)
        self.inorder(node.right, lst)
