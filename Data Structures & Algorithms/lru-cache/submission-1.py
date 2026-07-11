class Node:
        def __init__(self, key=-1, val=-1):
            self.next = None
            self.prev = None
            self.key = key
            self.val = val

class LRUCache:
    # We'll use the following:
    # 1. A doubly linked list to store the cache elements
    # 2. A map that stores the value -> node

    def __init__(self, capacity: int):
        # Setup the doubly linked list
        # we'll use the tail as the least recently used, and tail as most recently
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

        # Setup the actual cache
        self.cache = {}

        # setup capacity
        self.capacity = capacity

    def get(self, key: int) -> int:
        # if doesn't exist in cache, return -1
        if key not in self.cache:
            return -1

        # if it does exist, put it to most recently used
        node = self.cache[key]

        # remove from current position and put it on tail
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

        # node is deatached
        tail_prev = self.tail.prev
        tail_prev.next = node
        node.prev = tail_prev

        self.tail.prev = node
        node.next = self.tail

        return node.val
        

    def put(self, key: int, value: int) -> None:
        # if key exists, update the value and move it to lru position
        if key in self.cache:
            node = self.cache[key]
            node.val = value

            # remove from dll
            prev = node.prev
            nxt = node.next
            prev.next = nxt
            nxt.prev = prev
            
            # let's remove it from cache as well
            del self.cache[key]

        else:
            node = Node(key, value)

        # add to cache
        self.cache[key] = node


        # add to tail
        tail_prev = self.tail.prev
        tail_prev.next = node
        node.prev = tail_prev

        node.next = self.tail
        self.tail.prev = node


        # check capacity
        if len(self.cache) > self.capacity:
            # remove from head of dll and from cache
            node = self.head.next
            self.head.next = node.next
            node.next.prev = self.head

            del self.cache[node.key]

