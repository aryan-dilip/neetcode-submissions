import random


class RandomizedSet:
    def __init__(self):
        self.map = {}
        self.values = []

    def insert(self, val: int) -> bool:
        if val in self.map:
            return False

        # insert new val in values
        self.values.append(val)
        # insert new val in map
        self.map[val] = len(self.values) - 1

        return True
        

    def remove(self, val: int) -> bool:
        if val not in self.map:
            return False
        
        # get the index for val
        index = self.map[val]
        # put val for last index at the val's index
        last_val = self.values[-1]
        self.values[index] = last_val
        # update map for last val to point to the val's index
        self.map[last_val] = index
        # delete the last val from values
        self.values.pop()
        # remove val from the map
        del self.map[val]

        return True
        

    def getRandom(self) -> int:
        index = random.randint(0, len(self.values) - 1)
        return self.values[index]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()