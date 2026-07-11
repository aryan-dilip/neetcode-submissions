from collections import deque


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue_p, queue_q = deque(), deque()
        queue_p.append(p)
        queue_q.append(q)

        while queue_p and queue_q:
            for _ in range(len(queue_p)):
                p1 = queue_p.popleft()
                q1 = queue_q.popleft()

                if not p1 and not q1:
                    continue

                if not p1 or not q1 or p1.val != q1.val:
                    return False

                queue_p.append(p1.left)
                queue_p.append(p1.right)
                queue_q.append(q1.left)
                queue_q.append(q1.right)
                

        return True