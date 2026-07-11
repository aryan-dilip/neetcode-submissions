class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k

        used = [False] * len(nums)
        def backtrack(i, k, curr_sum):
            if k == 0:
                return True
            if curr_sum == target:
                return backtrack(0, k - 1, 0)

            for j in range(i, len(nums)):
                if used[j] or curr_sum + nums[j] > target:
                    continue

                used[j] = True
                if backtrack(j + 1, k, curr_sum + nums[j]):
                    return True
                used[j] = False

            return False

        return backtrack(0, k, 0)
