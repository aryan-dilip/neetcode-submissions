class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False

        target = total // 2
        # store all the counts we've seen
        # if any of the new value of the current value 
        # is equal tto the target, then we can return true
        cache = set() 
        cache.add(0)

        for num in nums:
            new_cache = set()
            for entry in cache:
                if num + entry == target:
                    return True
                new_cache.add(entry)
                new_cache.add(num + entry)

            cache = new_cache
        
        return False