class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        visited = set()
        max_non_repeating = 0

        for right in range(len(s)):  # visited = {}, left = 0, right = 0, max=0
            while s[right] in visited:
                visited.remove(s[left])
                left += 1
                max_non_repeating = max(max_non_repeating, right - left + 1)

            visited.add(s[right])

        return max(max_non_repeating, len(visited))
        