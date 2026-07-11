class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 2:
            return max(nums)

        def rob_non_circle(start: int, end: int):
            moneys = nums[start:end]

            rob1, rob2 = 0, 0
            for money in moneys:
                max_prof = max(
                    money + rob1,
                    rob2
                )
                rob1 = rob2
                rob2 = max_prof

            return rob2

        return max(
            rob_non_circle(0, len(nums) - 1),
            rob_non_circle(1, len(nums))
        )
