# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None

        # if root value is not equal to key
        if root.val < key:
            root.right = self.deleteNode(root.right, key)
        elif root.val > key:
            root.left = self.deleteNode(root.left, key)
        else:
            # root.val == key
            # start deletion
            if not root.left:
                return root.right
            elif not root.right:
                return root.left

            # both left and right root exist
            # find the min from the right subtree and replace the root's value
            # recursively delete that min node in right subtree
            curr = root.right
            while curr.left:
                curr = curr.left
            
            # replace root with curr's val
            root.val = curr.val
            root.right = self.deleteNode(root.right, curr.val)

        return root