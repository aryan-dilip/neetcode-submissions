# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # We first need to go from root and find the nodes for p and q
        # once that is done, we can start removing the common ones till the last common one
        def find_path(curr: 'TreeNode', dst: 'TreeNode', curr_path: list['TreeNode']):
            if not curr:
                return

            curr_path.append(curr)

            if curr.val == dst.val:
                return
            elif curr.val < dst.val:
                return find_path(curr.right, dst, curr_path)
            else:
                return find_path(curr.left, dst, curr_path)

        path_to_p = deque()
        find_path(root, p, path_to_p)

        path_to_q = deque()
        find_path(root, q, path_to_q)

        last_common = None
        while path_to_p and path_to_q and path_to_p[0] == path_to_q[0]:
            last_common = path_to_p.popleft()
            path_to_q.popleft()

        return last_common