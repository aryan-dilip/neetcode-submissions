class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        perms = [[]]
        for num in nums:
            new_perms = []
            for perm in perms:
                for i in range(len(perm) + 1):
                    curr = perm.copy()
                    curr.insert(i, num)
                    new_perms.append(curr)
            perms = new_perms
        return perms
        
        
    # # Recursive approach
    # def permute(self, nums: List[int]) -> List[List[int]]:
    #     if not nums:
    #         return [[]]

    #     retval = []
    #     perms = self.permute(nums[1:])
    #     for perm in perms:
    #         for i in range(len(perm) + 1):
    #             curr = perm.copy()
    #             curr.insert(i, nums[0])
    #             retval.append(curr)

    #     return retval
