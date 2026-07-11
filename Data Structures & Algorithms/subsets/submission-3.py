import copy 
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets, curr_set = [], []
        self.backtrack(0, nums, subsets, curr_set)
        return subsets

    def backtrack(self, i: int, nums: list[int], subsets: list[list[int]], curr_set: list[int]):
        if i >= len(nums):
            subsets.append(copy.deepcopy(curr_set))
            return

        # Case 1: include the current value
        curr_set.append(nums[i])
        self.backtrack(i + 1, nums, subsets, curr_set)

        # Case 2: not include the current value
        curr_set.pop()
        self.backtrack(i + 1, nums, subsets, curr_set)
