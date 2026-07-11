class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # This can be done by trying to put values in a dict/map
        # if we hit the same key, return True
        # if we are at the end of the list, return False
        count_map = {}
        for num in nums:
            if num in count_map:
                return True
            count_map[num] = 1

        return False
