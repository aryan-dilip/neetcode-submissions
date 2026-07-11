# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def min_node(self, node: Optional[TreeNode]) -> Optional[TreeNode]:
        while node and node.left:
            node = node.left
        
        return node

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # We need to first find the node in order to delete
        if not root:
            return None

        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else:
            # we found the node
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
            else:
                # Find the minimum value in the right subtree
                min_right = self.min_node(root.right)
                root.val = min_right.val
                root.right = self.deleteNode(root.right, min_right.val)

        return root