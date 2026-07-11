class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique = set()
        left, right = 0, 0
        res = 0

        while right < len(s):
            ch = s[right]

            if ch in unique:
                # iterate left till ch is not available
                while left < right:
                    ch_left = s[left]
                    unique.remove(ch_left)
                    left += 1
                    if ch_left == ch:
                        break

            unique.add(ch)
            right += 1

            res = max(res, right - left)

        return res


        