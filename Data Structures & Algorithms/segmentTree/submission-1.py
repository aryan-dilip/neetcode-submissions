class Node:
    def __init__(self, total: int, L: int, R: int):
        self.sum = total
        self.left: Node | None = None
        self.right: Node | None = None
        self.L = L
        self.R = R


class SegmentTree:
    def __init__(self, nums: list[int]):
        self.root = self.build(nums, 0, len(nums) - 1)

    def build(self, nums, L, R) -> Node:
        if L == R:
            return Node(nums[L], L, R)

        M = (L + R) // 2
        root: Node = Node(0, L, R)
        root.left = self.build(nums, L, M)
        root.right = self.build(nums, M + 1, R)
        root.sum = root.left.sum + root.right.sum
        return root

    def update(self, index: int, val: int) -> None:
        def helper(curr: Node):
            if not curr:
                return

            if curr.L == curr.R:
                curr.sum = val
                return

            M = (curr.L + curr.R) // 2
            if index <= M:
                if curr.left:
                    helper(curr.left)
            else:
                if curr.right:
                    helper(curr.right)

            if curr.left and curr.right:
                curr.sum = curr.left.sum + curr.right.sum

        helper(self.root)

    def query(self, L: int, R: int) -> int:
        def helper(curr: Node):
            if L <= curr.L and curr.R <= R:
                return curr.sum

            if L > curr.R or R < curr.L:
                return 0

            retval = 0
            if curr.left:
                retval += helper(curr.left)
            if curr.right:
                retval += helper(curr.right)

            return retval

        return helper(self.root)