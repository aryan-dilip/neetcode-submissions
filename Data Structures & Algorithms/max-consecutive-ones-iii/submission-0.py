class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        N = len(nums)
        left, right = 0, 0
        max_ones = 0
        num_zeros = 0

        while right < N:
            # add the value at right
            # if num_zeros increased, increase l and reduce length

            val_right = nums[right]
            right += 1
            if val_right == 0:
                num_zeros += 1

            while num_zeros > k:
                if nums[left] == 0:
                    num_zeros -= 1
                left += 1

            # we don't do right - left + 1 because we incremented right
            max_ones = max(max_ones, right - left)

        return max_ones
