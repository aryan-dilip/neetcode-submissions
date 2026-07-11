class MedianFinder:
    def __init__(self):
        self.small = [] # max heap
        self.large = [] # min heap 

    def addNum(self, num: int) -> None:
        if not self.large or num < self.large[0]:
            # push to small
            heapq.heappush(self.small, -1 * num)
        else:
            # push to large
            heapq.heappush(self.large, num)

        if len(self.small) - len(self.large) > 1:
            max_small = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, max_small)
        elif len(self.large) - len(self.small) > 1:
            heapq.heappush(self.small, -1 * heapq.heappop(self.large))
        

    def findMedian(self) -> float:
        if len(self.small) == len(self.large):
            return (-1 * self.small[0] + self.large[0]) / 2

        if len(self.small) > len(self.large):
            return -1 * self.small[0]

        return self.large[0]
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()