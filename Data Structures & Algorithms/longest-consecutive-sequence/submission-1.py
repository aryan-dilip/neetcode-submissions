class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0

        for n in nums:
            if n - 1 in num_set:
                continue

            cur = n
            sequence_size = 0
            while cur in num_set:
                sequence_size += 1
                cur = cur + 1
            
            longest = max(longest, sequence_size)

        return longest