class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                # min value is somewhere to the right
                left = mid + 1
            else:
                # either min value is mid or somewhere to the left
                right = mid

        # this will break when left == right or left overshoots right
        # but we are using right to keep track of the min value
        return nums[right]
