import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quick_select(l, r):
            pivot = nums[r]
            pi = l

            for i in range(l, r):
                if nums[i] <= pivot:
                    nums[pi], nums[i] = nums[i], nums[pi]
                    pi += 1
            
            nums[pi], nums[r] = nums[r], nums[pi]

            if pi > k:
                return quick_select(l, pi-1)
            elif pi < k:
                return quick_select(pi + 1, r)
            else:
                return nums[pi]

        return quick_select(0, len(nums) - 1)