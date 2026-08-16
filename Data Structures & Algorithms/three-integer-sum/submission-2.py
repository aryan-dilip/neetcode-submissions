class Solution:
    def twoSum(self, nums: List[int], start, target):
        component_sum = {}
        seen = set()

        res = []

        for i in range(start, len(nums)):
            if nums[i] in component_sum and nums[i] not in seen:
                res.append((component_sum[nums[i]], i))
                seen.add(nums[i])

            component_sum[target - nums[i]] = i

        return res

    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res = []
        i = 0
        while i < len(nums) - 2:
            if i > 0 and nums[i] == nums[i - 1]:
                i += 1
                continue
            possibilities = self.twoSum(nums, i + 1, -nums[i])

            for j, k in possibilities:
                res.append([nums[i], nums[j], nums[k]])

            i += 1

        return res
