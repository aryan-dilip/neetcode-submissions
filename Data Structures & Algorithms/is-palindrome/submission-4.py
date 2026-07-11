import unittest


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -=1 

        return True

            

class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertTrue(s.isPalindrome("Was it a car or a cat I saw?"))
        self.assertFalse(s.isPalindrome("tab a cat"))
