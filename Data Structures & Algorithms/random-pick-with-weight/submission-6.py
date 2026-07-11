import random


class Solution:
    def __init__(self, w: List[int]):
        # 1. Create a prefix array which stores the range for a particular index 
        #    on a number line
        self.prefix = []
        total = 0
        for weight in w:
            total += weight
            self.prefix.append(total)

        # 2. also store the total which will be used to get random values
        self.total = total
        
    def pickIndex(self) -> int:
        # 1. pick a random number within the range of number line
        target = random.randint(1, self.total)

        for i in range(len(self.prefix)):
            if target <= self.prefix[i]:
                return i

