from collections import Counter, defaultdict
import unittest


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count_t = Counter(t)
        need = len(count_t.keys())

        left = right = 0
        have = 0
        count_s = defaultdict(int)
        res = ""
        length = len(s) + 1

        while right < len(s):
            ch = s[right]
            count_s[ch] += 1
            right += 1
            if ch in count_t and count_s[ch] == count_t[ch]:
                have += 1

            while have == need:
                 # have == need
                 if (right - left) < length:
                     length = right - left
                     res = s[left:right]
                 ch = s[left]
                 count_s[ch] -= 1
                 left += 1

                 if ch in count_t and count_s[ch] < count_t[ch]:
                     have -= 1

        return "" if length == (len(s) + 1) else res


class Test(unittest.TestCase):
    def test_given(self):
        sol = Solution()

        s = "OUZODYXAZV"
        t = "XYZ"
        self.assertEqual("YXAZ", sol.minWindow(s, t))

        s = "xyz"
        t = "xyz"
        self.assertEqual("xyz", sol.minWindow(s, t))

        s = "x"
        t = "xy"
        self.assertEqual("", sol.minWindow(s, t))
