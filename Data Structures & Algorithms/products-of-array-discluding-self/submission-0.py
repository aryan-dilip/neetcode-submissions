class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        retval = [1] * n

        # prefix
        for i in range(1, n):
            retval[i] = retval[i - 1] * nums[i - 1]
        suffix = 1
        for i in range(n - 1, -1, -1):
            retval[i] *= suffix
            suffix = suffix * nums[i]

        return retval
        