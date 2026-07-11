import unittest


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        left, right = 0, 0
        visit = set()
        res = 0

        while right < n:
            ch = s[right]
            while ch in visit:
                visit.remove(s[left])
                left += 1

            visit.add(ch)
            right += 1
            res = max(res, right - left)

        return res


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual(3, s.lengthOfLongestSubstring("zxyzxyz"))
        self.assertEqual(1, s.lengthOfLongestSubstring("xxxx"))
