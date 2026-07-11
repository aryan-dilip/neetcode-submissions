class Solution:
    def isPalindrome(self, s: str) -> bool:
        # We can start with two pointers left and right at the beginning and end of the array
        # Once that is done, we can iterate and see if values at left and right matches
        # if they do, increment left and right, else return false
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
            right -= 1
        return True
        