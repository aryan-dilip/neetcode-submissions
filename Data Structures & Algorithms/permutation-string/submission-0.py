import unittest
from collections import Counter, defaultdict


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)

        if window > len(s2):
            return False

        s1_count = Counter(s1)
        left, right = 0, window - 1
        window_count = Counter(s2[left:right])

        while right < len(s2):
            window_count[s2[right]] += 1

            if window_count == s1_count:
                return True

            if window_count[s2[left]] == 1:
                del window_count[s2[left]]
            else:
                window_count[s2[left]] -= 1
            left += 1
            right += 1

        return False


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertTrue(s.checkInclusion("abc", "lecabee"))
        self.assertFalse(s.checkInclusion("abc", "lecaabee"))
