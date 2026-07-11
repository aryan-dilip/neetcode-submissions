class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # Create a count map {1: 2, 2: 3} and so on
        counts = collections.Counter(nums)
        perms = []

        def permutations(perm: list[int]):
            if len(perm) == len(nums):
                perms.append(perm.copy())
                return
            
            for num in counts:
                if counts[num] > 0:
                    # insert num
                    perm.append(num)
                    counts[num] -= 1
                    permutations(perm)

                    # remove num
                    counts[num] += 1
                    perm.pop()

        permutations([])
        return perms


        
    
        
