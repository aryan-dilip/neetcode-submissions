class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        # compute lowest index
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        pivot = left
        if target == nums[pivot]:
            return pivot

        if target <= nums[len(nums) - 1] and nums[pivot] < target:
            left, right = pivot, len(nums) - 1
        else:
            left, right = 0, pivot

        print(f"left={left}, right={right}")

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                return mid

        return -1

