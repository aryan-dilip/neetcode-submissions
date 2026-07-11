import unittest


class Solution:
    def isPalindrome(self, s: str) -> bool:
        # preprocess
        s = s.lower()
        alnumstr = ""
        for ch in s:
            if ch.isalnum():
                alnumstr += ch


        return alnumstr == alnumstr[::-1]


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertTrue(s.isPalindrome("Was it a car or a cat I saw?"))
        self.assertFalse(s.isPalindrome("tab a cat"))

