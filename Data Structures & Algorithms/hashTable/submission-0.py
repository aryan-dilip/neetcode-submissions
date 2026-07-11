class Pair:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value

class HashTable:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.map = [None] * self.capacity

    def insert(self, key: int, value: int) -> None:
        # Hash the key
        index = self._hash(key)

        # Need to increment the index if the space is not available
        # (Open Addressing Concept)
        while True:
            if self.map[index] is not None:
                if self.map[index].key == key:
                    # just update the value
                    self.map[index].value = value
                    break
                
                # its a different key, we need to increment the index and continue
                index += 1
                continue

            # Nothing at that index, let's add a pair
            self.map[index] = Pair(key, value)
            self.size += 1
            if self.size / self.capacity >= 0.5:
                self.resize()

            break
    def get(self, key: int) -> int:
        index = self._hash(key)
        
        while self.map[index] is not None:
            if self.map[index].key == key:
                return self.map[index].value
            index += 1

        return -1

    def remove(self, key: int) -> bool:
        index = self._hash(key)
        
        while self.map[index] is not None:
            if self.map[index].key == key:
                # remove from the map
                self.map[index] = None
                self.size -= 1
                return True
            index += 1
        return False

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        # need to double the capacity and then move the items to the new map
        self.capacity = 2 * self.capacity
        self.size = 0
        old_map = self.map
        self.map = [None] * self.capacity

        for entry in old_map:
            if entry:
                self.insert(entry.key, entry.value)

    def _hash(self, key: int) -> int:
        return key % self.capacity
