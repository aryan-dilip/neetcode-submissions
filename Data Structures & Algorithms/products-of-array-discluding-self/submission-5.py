class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        result = [1] * N

        prod = 1
        for i in range(N):
            result[i] = prod
            prod *= nums[i]

        prod = 1
        for i in range(N - 1, -1, -1):
            result[i] *= prod
            prod *= nums[i]

        return result
