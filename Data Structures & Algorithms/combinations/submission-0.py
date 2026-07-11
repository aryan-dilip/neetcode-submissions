class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        subsets, curr_set = [], []
        self.backtrack(1, n, k, subsets, curr_set)
        return subsets

    def backtrack(self, i: int, n: int, k: int, subsets: int, curr_set: int) -> None:
        if len(curr_set) == k:
            subsets.append(curr_set.copy())
            return
        if i > n:
            return

        for j in range(i, n + 1):
            curr_set.append(j)
            self.backtrack(j + 1, n, k, subsets, curr_set)
            curr_set.pop()


        # # include i
        # curr_set.append(i)
        # self.backtrack(i + 1, n, k, subsets, curr_set)

        # # not include i
        # curr_set.pop()
        # self.backtrack(i + 1, n, k, subsets, curr_set)