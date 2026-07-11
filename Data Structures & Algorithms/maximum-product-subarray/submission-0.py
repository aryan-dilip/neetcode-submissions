class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product, min_product = 1, 1

        res = max(nums)
        for num in nums:
            if num == 0:
                max_product, min_product = 1, 1
                continue
            
            tmp = max_product * num
            max_product = max(num * max_product, num * min_product, num)
            min_product = min(tmp, num * min_product, num)
            res = max(res, max_product)
            
        return res