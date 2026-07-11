class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        size = len(nums)
        retval = [0] * 2 * size

        for i in range(size):
            retval[i] = retval[i + size] = nums[i]

        return retval