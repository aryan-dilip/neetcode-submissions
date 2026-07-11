import unittest
from collections import defaultdict


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        left, right = 0, 0
        freq = defaultdict(int)
        res = 0

        def is_valid(left, right):
            max_freq = max(freq.values())
            required_sub = (right - left) - max_freq

            return required_sub <= k

        while right < n:
            freq[s[right]] += 1
            right += 1

            while not is_valid(left, right):
                freq[s[left]] -= 1
                left += 1

            res = max(res, right - left)

        return res


class test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual(4, s.characterReplacement("XYYX", 2))
        self.assertEqual(5, s.characterReplacement("AAABABB", 1))
