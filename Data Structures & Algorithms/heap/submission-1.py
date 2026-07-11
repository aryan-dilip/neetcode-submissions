class MinHeap:
    def __init__(self):
        self.heap = [0] # need to start heap at index 1

    def top(self) -> int:
        if len(self.heap) <= 1:
            return -1
        return self.heap[1]

    def push(self, val: int) -> None:
        self.heap.append(val) # add to the end
        self._bubble_up(len(self.heap) - 1)

    def pop(self) -> int:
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

    def _bubble_down(self, index: int) -> None:
        heap_size = len(self.heap)
        while 2 * index < heap_size:
            l_child = 2 * index
            r_child = 2 * index + 1

            if r_child < heap_size and self.heap[r_child] < self.heap[index] and \
                self.heap[r_child] < self.heap[l_child]:
                self.heap[index], self.heap[r_child] = self.heap[r_child], self.heap[index]
                index = r_child
            elif self.heap[l_child] < self.heap[index]:
                self.heap[index], self.heap[l_child] = self.heap[l_child], self.heap[index]
                index = l_child
            else:
                break

    def _bubble_up(self, index: int) -> None:
        while index > 1 and self.heap[index] < self.heap[index // 2]:
            self.heap[index], self.heap[index // 2] = self.heap[index // 2], self.heap[index]
            index = index // 2
