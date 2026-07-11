from collections import deque


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.queue = deque()
        self._build(root)
    
    def _build(self, node: TreeNode | None):
        if not node:
            return
        
        self._build(node.left)
        self.queue.append(node.val)
        self._build(node.right)


    def next(self) -> int:
        return self.queue.popleft()
        

    def hasNext(self) -> bool:
        return len(self.queue) > 0
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()