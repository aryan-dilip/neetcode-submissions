class Node:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class Deque:
    def __init__(self):
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.length = 0

    def is_empty(self):
        return self.length == 0

    def push(self, val):
        # adds to the end of the list
        new_node = Node(val)
        
        prev_node = self.tail.prev

        prev_node.next = new_node
        new_node.next = self.tail

        self.tail.prev = new_node
        new_node.prev = prev_node
        self.length += 1

    def pop(self):
        # removes from the front of the list
        if self.is_empty():
            return -1
        
        next_node = self.head.next

        self.head.next = next_node.next
        next_node.next.prev = self.head

        self.length -= 1

        return next_node.val

    def size(self):
        return self.length

class MyStack:
    def __init__(self):
        self.queue = Deque()

    def push(self, x: int) -> None:
        self.queue.push(x)

    def pop(self) -> int:
        # need to move the nodes from a queue to a temp queue
        new_queue = Deque()

        while self.queue.size() > 1:
            new_queue.push(self.queue.pop())
        
        retval = self.queue.pop()

        self.queue = new_queue

        return retval


    def top(self) -> int:
        new_queue = Deque()
        last_val = None

        while self.queue.size() > 0:
            last_val = self.queue.pop()
            new_queue.push(last_val)

        self.queue = new_queue

        return last_val

    def empty(self) -> bool:
        return self.queue.is_empty()


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()