class Solution:
    def rob(self, nums: List[int]) -> int:
        N = len(nums)
        if N <= 2:
            return max(nums)

        def house_rob(start: int, end: int):
            # Since this is an internal method
            # we are assuming that the indexes are correct
            rob1, rob2 = 0, 0
            for i in range(start, end + 1):
                max_rob = max(
                    rob1 + nums[i],
                    rob2
                )
                rob1 = rob2
                rob2 = max_rob

            return rob2

        return max(
            house_rob(0, N - 2),
            house_rob(1, N - 1)
        )