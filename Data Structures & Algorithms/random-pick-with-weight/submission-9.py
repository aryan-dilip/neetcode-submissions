import random


class Solution:
    def __init__(self, w: List[int]):
        self.prefix_sum = []
        total = 0
        for weight in w:
            total += weight
            self.prefix_sum.append(total)

        self.total = total

    def pickIndex(self) -> int:
        target = random.randint(0, self.total)

        # find the first index whose prefix_sum >= target
        index = -1
        left, right = 0, len(self.prefix_sum) - 1

        # binary search
        while left <= right:
            mid = (left + right) // 2

            if self.prefix_sum[mid] >= target:
                index = mid
                # continue looking
                right = mid - 1
            else:
                left = mid + 1

        return index
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()