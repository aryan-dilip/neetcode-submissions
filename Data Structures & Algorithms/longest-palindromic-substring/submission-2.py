class Solution:
    def longestPalindrome(self, s: str) -> str:
        # TC: O(n^2)
        # SC: O(1)
        N = len(s)

        # helper method
        def get_palindrome(left: int, right: int) -> tuple[str, int]:
            res = ""
            while left >= 0 and right < N and s[left] == s[right]:
                res = s[left: right + 1]
                left -= 1
                right += 1
            return res, len(res)

        res = ""
        for i in range(len(s)):
            # odd palindrome
            odd, size = get_palindrome(i, i)
            if len(res) < size:
                res = odd
            
            # even palindrome
            even, size = get_palindrome(i, i + 1)
            if len(res) < size:
                res = even
            
        return res