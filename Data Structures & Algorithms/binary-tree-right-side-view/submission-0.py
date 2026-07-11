# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        retval = []
        queue = deque()

        if root:
            queue.append(root)

        while len(queue) > 0:
            # we need to find the left most value and append it to the queue
            # we'll then skip the rest
            level_covered = False
            for i in range(len(queue)):
                curr = queue.popleft()
                if not level_covered:
                    retval.append(curr.val)
                    level_covered = True
                if curr.right:
                    queue.append(curr.right)
                if curr.left:
                    queue.append(curr.left)

        return retval