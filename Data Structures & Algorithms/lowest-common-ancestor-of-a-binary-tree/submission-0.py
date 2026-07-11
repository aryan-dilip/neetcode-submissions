class Solution:
    def lowestCommonAncestor(
        self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode'
    ) -> 'TreeNode':
        # Since this is a Binary Tree, we don't know where the value will be
        # by comparing the values. Therefore, we'll need to go to both left
        # and right nodes, then figure out if both p and q are in the right node
        # or p and q are in the left node. or p is on left and q is on right

        # Base Case
        if not root or root == p or root == q:
            return root
        
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root

        return left if left else right