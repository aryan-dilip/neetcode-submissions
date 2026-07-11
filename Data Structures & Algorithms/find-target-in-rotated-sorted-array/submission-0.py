class Solution:
    def search(self, nums: List[int], target: int) -> int:
        N = len(nums)

        def find_min_index() -> int:
            """ Returns the index of the minimum value in the rotated sorted array """
            left, right = 0, N - 1
            while left < right:
                mid = (left + right) // 2

                if nums[mid] > nums[right]:
                    left = mid + 1
                else:
                    right = mid

            return left

        min_index = find_min_index()
        # Now we know where the minimum value is
        # Check the following:
        # is target between nums[min] and nums[right]
        #   if yes, then compute a binary search there
        # else, compute the binary search on the left subset

        min_val = nums[min_index]
        if min_val == target:
            return min_index

        if min_val < target and target <= nums[N - 1]:
            left = min_index
            right = N - 1
        else:
            left = 0
            right = min_index
            
        def binary_search(left, right):
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return -1

        return binary_search(left, right)
        