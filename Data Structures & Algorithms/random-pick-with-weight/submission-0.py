import random


class Solution:

    def __init__(self, w: List[int]):
        self.prefix = []
        weight_sum = 0
        for weight in w:
            weight_sum += weight
            self.prefix.append(weight_sum)
        self.total = weight_sum

    def pickIndex(self) -> int:
        # 1. choose a random value from the number line
        target = random.randint(1, self.total)

        # 2. search the index where this target lies
        left, right = 0, len(self.prefix) - 1
        while left < right:
            mid = (left + right) // 2
            if self.prefix[mid] < target:
                left = mid + 1
            else:
                right = mid

        return left
         
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()