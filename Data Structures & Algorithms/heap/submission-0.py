class MinHeap:
    def __init__(self):
        self.heap = [0]

    def top(self) -> int:
        if len(self.heap) == 1:
            return -1
        return self.heap[1]

    def push(self, val: int) -> None:
        # The idea behind push is that we'll first append the value to the heap
        # Then we'll compare the val added with its parent and keep replacing till
        # all the children are less than the value
        self.heap.append(val)
        self._bubble_up(len(self.heap) - 1)

    def pop(self) -> int:
        # The idea behind popping is that we'll replace the last val with the root
        # Then we'll recursively change root value till the heap order is satisfied
        if len(self.heap) <= 1:
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()

        retval = self.heap[1]
        self.heap[1], self.heap[-1] = self.heap[-1], self.heap[1]
        self.heap.pop()
        self._bubble_down(1)
        return retval

    def heapify(self, nums: List[int]) -> None:
        self.heap = [0] + nums
        for i in reversed(range(1, len(self.heap) // 2 + 1)):
            self._bubble_down(i)

    def _bubble_up(self, index: int) -> None:
        while index > 1 and self.heap[index] < self.heap[index // 2]:
            self.heap[index // 2], self.heap[index] = self.heap[index], self.heap[index // 2]
            index = index // 2

    def _bubble_down(self, index: int) -> None:
        while 2 * index < len(self.heap):
            l_child = 2 * index
            r_child = 2 * index + 1
            
            if r_child < len(self.heap) and \
                self.heap[index] > self.heap[r_child] and \
                self.heap[r_child] < self.heap[l_child]:
                self.heap[index], self.heap[r_child] = self.heap[r_child], self.heap[index]
                index = r_child
            elif self.heap[l_child] < self.heap[index]:
                self.heap[index], self.heap[l_child] = self.heap[l_child], self.heap[index]
                index = l_child
            else:
                break

