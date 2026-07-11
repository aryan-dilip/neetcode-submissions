class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        N = len(candidates)
        subsets, curr_set = [], []
        
        def backtrack(i: int, curr_set: list[int], curr_sum: int):
            if curr_sum == target:
                subsets.append(curr_set.copy())
                return
            if i > N - 1 or curr_sum > target:
                return

            # include the current value
            curr_set.append(candidates[i])
            backtrack(i, curr_set, curr_sum + candidates[i])

            # not include the current value
            curr_set.pop()
            backtrack(i + 1, curr_set, curr_sum)

        backtrack(0, curr_set, 0)

        return subsets