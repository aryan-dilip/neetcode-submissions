import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Objective: Kth largest from unsorted array
        # we can do this with min heap by creating an array of k elements
        # at each point, if the nums[i] > min_heap[0], we add it into heap and pop the first one
        # else continue
        # return min_heap[0]

        min_heap = nums[:k]
        heapq.heapify(min_heap)

        for num in nums[k:]:
            if num > min_heap[0]:
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, num)

        return min_heap[0]
