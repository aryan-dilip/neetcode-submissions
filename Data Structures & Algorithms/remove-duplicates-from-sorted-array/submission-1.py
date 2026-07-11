class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # This can be done by utilizing left and right pointers
        # We can intialize the left pointer as 1 since nums[0] will be always unique
        # Then we can iterate from the list and check if nums[right] != nums[right - 1]
        # in that case, we are seeing a unique value and we'll put that nums[left]
        # and increment left
        if len(nums) == 0:
            return 0

        left = 1
        for right in range(1, len(nums)):
            if nums[right] != nums[right - 1]:
                nums[left] = nums[right]
                left += 1
        return left

        