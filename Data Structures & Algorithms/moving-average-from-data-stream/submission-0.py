from collections import deque


class MovingAverage:
    def __init__(self, size: int):
        self.size = size
        self.queue = deque()
        self.curr_sum = 0

    def next(self, val: int) -> float:
        # 1. add val to the queue, increase curr_sum
        self.queue.append(val)
        self.curr_sum += val
        # 2. if queue size > size, pop the left value reduce from sum
        if len(self.queue) > self.size:
            removing = self.queue.popleft()
            self.curr_sum -= removing
        # 3. calculate average and return
        return self.curr_sum / len(self.queue)
        


# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)
