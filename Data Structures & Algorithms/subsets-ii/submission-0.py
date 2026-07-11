import copy


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        subsets, curr_set = [], []
        # we need to sort the nums to keep the duplicates together
        nums.sort()

        def backtrack(i: int, curr_set: list[int]):
            # base case
            if i >= len(nums):
                subsets.append(copy.deepcopy(curr_set))
                return

            # case 1: include
            curr_set.append(nums[i])
            backtrack(i + 1, curr_set)

            # case 2: don't include (+ duplicates)
            curr_set.pop()
            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1
            backtrack(i + 1, curr_set)

        backtrack(0, curr_set)

        return subsets

    # def backtrack(self, i: int, nums: list[int], subsets: list[list[int]], curr_set: list[int]) -> None:
    #     # Base case: i out of bounds
    #     if i >= len(nums):
    #         subsets.append(copy.deepcopy(curr_set))
    #         return

    #     # Case 1: include the current number
    #     curr_set.append(nums[i])
    #     self.backtrack(i + 1, nums, subsets, curr_set)

    #     # Case 2: don't include the current number and its duplicates
    #     curr_set.pop()
    #     while i < len(nums) - 1 and nums[i] == nums[i + 1]:
    #         i += 1
    #     self.backtrack(i + 1, nums, subsets, curr_set)