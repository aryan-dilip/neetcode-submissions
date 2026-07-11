class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        N = len(candidates)
        subsets, curr_set = [], []
        candidates.sort()

        def backtrack(i: int, curr_set: list[int], curr_sum: int):
            if curr_sum == target:
                subsets.append(curr_set.copy())
                return

            if i >= N or curr_sum > target:
                return

            # include i
            curr_set.append(candidates[i])
            backtrack(i + 1, curr_set, curr_sum + candidates[i])

            # not include i and duplicates
            curr_set.pop()
            while (i + 1) < N and candidates[i] == candidates[i + 1]:
                i = i + 1

            backtrack(i + 1, curr_set, curr_sum)

        backtrack(0, curr_set, 0)
        return subsets