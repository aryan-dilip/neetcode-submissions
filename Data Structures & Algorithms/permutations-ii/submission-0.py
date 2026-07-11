class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        counts = collections.Counter(nums) # This will give us a count map {1: 2, 2: 1}
        N = len(nums)

        # backtrack over the counts and create permutaitons
        def backtrack():
            # base case -> len of permutaion is achieved
            if len(perm) == N:
                res.append(perm.copy())
                return

            # iterate through the map and create new combinations
            for num in counts:
                if counts[num] > 0:
                    # add the curr num and generate a new combination
                    perm.append(num)
                    counts[num] -= 1
                    backtrack()

                    # remove the added num for generating different combinations
                    perm.pop()
                    counts[num] += 1

        backtrack()
        return res