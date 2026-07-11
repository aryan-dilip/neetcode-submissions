class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        
        def dfs(curr_set):
            if len(curr_set) == len(nums):
                res.append(curr_set.copy())
                return

            for num in nums:
                if num in curr_set:
                    continue

                # add curr val in nums
                curr_set.append(num)
                dfs(curr_set)

                # release num
                curr_set.pop()

        dfs([])
        return res
                