class RandomizedSet:
    def __init__(self):
        self.vals = [] # stores the values
        self.map = {} # maps the value -> index in the list

    def insert(self, val: int) -> bool:
        if val in self.map:
            return False
        
        # perform insertion
        index = len(self.vals)
        self.map[val] = index
        self.vals.append(val)

        return True
        

    def remove(self, val: int) -> bool:
        if val not in self.map:
            return False
        
        # replace removing val with the last value
        index = self.map[val]
        last_value = self.vals[-1]
        self.vals[index] = last_value

        # update the map with the new index
        self.map[last_value] = index

        # delete the last entity from the list as well as val from map
        del self.map[val]
        self.vals.pop()

        return True
        

    def getRandom(self) -> int:
        return random.choice(self.vals)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()